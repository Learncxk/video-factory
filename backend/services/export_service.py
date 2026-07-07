"""Export service — generate project export files."""

import csv
import json
from pathlib import Path
from sqlalchemy.orm import Session

from ..models import Project
from ..config import PROJECTS_DIR


async def export_project(db: Session, project_id: int) -> Path:
    """Export all project assets to a directory.

    Returns the export directory path.
    """
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise ValueError(f"Project {project_id} not found")

    # Preload relationships
    _ = project.topics
    _ = project.scripts
    _ = project.shots

    export_dir = PROJECTS_DIR / str(project_id)
    export_dir.mkdir(parents=True, exist_ok=True)

    # Get first script
    script = project.scripts[0] if project.scripts else None

    # ── brief.md ──
    brief_content = f"""# {project.title or '未命名项目'}

## 栏目方向
{_series_name(project.series_type)}

## 主题关键词
{project.seed_keywords or '未设置'}

## 目标受众
{project.audience or '未设置'}

## 叙事角度
{project.angle or '未设置'}

## 选题
{project.topic or '未生成'}

## 创作简报
{script.brief if script else '未生成'}
"""
    (export_dir / "brief.md").write_text(brief_content, encoding="utf-8")

    # ── script.md ──
    if script:
        (export_dir / "script.md").write_text(script.script_text, encoding="utf-8")

    # ── voiceover.txt ──
    if script:
        (export_dir / "voiceover.txt").write_text(script.voiceover_text, encoding="utf-8")

    # ── shotlist.csv ──
    with open(export_dir / "shotlist.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["镜头", "口播文本", "画面目标", "图片提示词", "字幕", "时长(秒)"])
        for shot in sorted(project.shots, key=lambda s: s.index):
            writer.writerow([
                shot.index,
                shot.voiceover,
                shot.visual_goal,
                shot.image_prompt,
                shot.subtitle_text,
                shot.duration,
            ])

    # ── image_prompts.md ──
    prompts_lines = ["# AI 配图提示词\n"]
    for shot in sorted(project.shots, key=lambda s: s.index):
        prompts_lines.append(f"## 镜头 {shot.index}\n")
        prompts_lines.append(f"**画面目标**：{shot.visual_goal}\n")
        prompts_lines.append(f"**提示词**：{shot.image_prompt}\n")
    (export_dir / "image_prompts.md").write_text("\n".join(prompts_lines), encoding="utf-8")

    # ── captions.srt ──
    srt_lines = []
    idx = 1
    time_cursor = 0.0
    for shot in sorted(project.shots, key=lambda s: s.index):
        start_sec = time_cursor
        end_sec = start_sec + shot.duration
        srt_lines.append(str(idx))
        srt_lines.append(f"{_srt_time(start_sec)} --> {_srt_time(end_sec)}")
        srt_lines.append(shot.subtitle_text)
        srt_lines.append("")
        idx += 1
        time_cursor = end_sec
    (export_dir / "captions.srt").write_text("\n".join(srt_lines), encoding="utf-8")

    # ── metadata.json ──
    metadata = {
        "project_id": project.id,
        "title": project.title,
        "series_type": project.series_type,
        "seed_keywords": project.seed_keywords,
        "topic": project.topic,
        "audience": project.audience,
        "angle": project.angle,
        "status": project.status,
        "cost_mode": project.cost_mode,
        "created_at": project.created_at.isoformat() if project.created_at else None,
        "updated_at": project.updated_at.isoformat() if project.updated_at else None,
        "scripts_count": len(project.scripts),
        "shots_count": len(project.shots),
    }
    (export_dir / "metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    return export_dir


def _series_name(series_type: str) -> str:
    mapping = {
        "personality_manual": "人格说明书",
        "fate_clinic": "命运分诊室",
        "reverse_shuangwen": "反向爽文人生",
        "human_observation": "当代人类观察",
    }
    return mapping.get(series_type, series_type)


def _srt_time(seconds: float) -> str:
    """Convert seconds to SRT timestamp format (HH:MM:SS,mmm)."""
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    ms = int((seconds - int(seconds)) * 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
