"""LLM service — orchestrates prompt construction and provider calls."""

from ..providers import get_provider
from ..prompts.series_prompts import SERIES_CONFIG
from ..prompts.script_prompts import (
    TOPIC_GENERATION_PROMPT,
    SCRIPT_GENERATION_PROMPT,
    SCRIPT_REVISE_PROMPT,
    STORYBOARD_GENERATION_PROMPT,
    REVISE_STYLES,
)


async def generate_topics(
    series_type: str,
    keywords: str,
    audience: str,
    angle: str,
    count: int = 6,
) -> list[dict]:
    """Generate topic ideas using the LLM provider."""
    config = SERIES_CONFIG.get(series_type, SERIES_CONFIG["personality_manual"])
    provider = get_provider()

    prompt = TOPIC_GENERATION_PROMPT.format(
        topic_count=count,
        series_name=config["name"],
        series_description=config["description"],
        series_tone=config["tone"],
        keywords=keywords or "日常生活中的心理状态",
        audience=audience or "20-35岁城市青年",
        angle=angle or "第一人称反思",
    )

    result = await provider.generate_json(
        system_prompt=config["system_prompt"],
        user_prompt=prompt,
    )

    return result.get("topics", [])


async def generate_script(
    series_type: str,
    keywords: str,
    audience: str,
    angle: str,
    topic_title: str,
) -> dict:
    """Generate a full script using the LLM provider."""
    config = SERIES_CONFIG.get(series_type, SERIES_CONFIG["personality_manual"])
    provider = get_provider()

    opening = config["opening"].format(topic=topic_title)

    prompt = SCRIPT_GENERATION_PROMPT.format(
        series_name=config["name"],
        series_description=config["description"],
        series_tone=config["tone"],
        keywords=keywords or "日常生活中的心理状态",
        audience=audience or "20-35岁城市青年",
        angle=angle or "第一人称反思",
        topic_title=topic_title,
        opening=opening,
    )

    result = await provider.generate_json(
        system_prompt=config["system_prompt"],
        user_prompt=prompt,
    )

    return result


async def revise_script(
    script_text: str,
    voiceover_text: str,
    style: str,
) -> dict:
    """Revise a script with a given style."""
    style_config = REVISE_STYLES.get(style, REVISE_STYLES["cooler"])
    provider = get_provider()

    prompt = SCRIPT_REVISE_PROMPT.format(
        script_text=script_text,
        voiceover_text=voiceover_text,
        style_name=style_config["name"],
        style_instructions=style_config["instructions"],
    )

    result = await provider.generate_json(
        system_prompt="你是一个专业的短视频编剧，擅长根据不同风格改写脚本。保持核心内容不变，只调整语气和表达方式。",
        user_prompt=prompt,
    )

    return result


async def generate_storyboard(
    script_text: str,
    voiceover_text: str,
    style: str = "现实主义电影感",
) -> list[dict]:
    """Generate storyboard shots from a script."""
    provider = get_provider()

    prompt = STORYBOARD_GENERATION_PROMPT.format(
        script_text=script_text,
        voiceover_text=voiceover_text,
        style=style,
    )

    result = await provider.generate_json(
        system_prompt="你是一个电影分镜师。把口播脚本切成8-16个镜头，每个镜头包含画面描述和AI配图提示词。",
        user_prompt=prompt,
    )

    return result.get("shots", [])
