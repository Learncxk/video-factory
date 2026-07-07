"""Project service — CRUD operations."""

from typing import Optional
from sqlalchemy.orm import Session

from ..models import Project, GeneratedTopic, Script, Shot
from ..schemas import ProjectCreate, ProjectUpdate


def list_projects(db: Session) -> list[Project]:
    """List all projects, newest first."""
    return db.query(Project).order_by(Project.updated_at.desc()).all()


def get_project(db: Session, project_id: int) -> Optional[Project]:
    """Get a single project by id."""
    return db.query(Project).filter(Project.id == project_id).first()


def get_project_detail(db: Session, project_id: int) -> Optional[Project]:
    """Get a project with all related data eagerly loaded."""
    project = db.query(Project).filter(Project.id == project_id).first()
    if project:
        # Access relationships to trigger loading
        _ = project.topics
        _ = project.scripts
        _ = project.shots
    return project


def create_project(db: Session, data: ProjectCreate) -> Project:
    """Create a new project."""
    project = Project(
        title=data.title,
        series_type=data.series_type,
        seed_keywords=data.seed_keywords,
        audience=data.audience,
        angle=data.angle,
        cost_mode=data.cost_mode,
        status="draft",
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


def update_project(db: Session, project_id: int, data: ProjectUpdate) -> Optional[Project]:
    """Update project fields."""
    project = get_project(db, project_id)
    if not project:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(project, key, value)
    db.commit()
    db.refresh(project)
    return project


def delete_project(db: Session, project_id: int) -> bool:
    """Delete a project and all related data."""
    project = get_project(db, project_id)
    if not project:
        return False
    db.delete(project)
    db.commit()
    return True


def save_topics(db: Session, project_id: int, topics_data: list[dict]) -> list[GeneratedTopic]:
    """Save generated topics for a project."""
    # Clear existing topics
    project = get_project(db, project_id)
    if project:
        for t in project.topics:
            db.delete(t)

    topics = []
    for t in topics_data:
        topic = GeneratedTopic(
            project_id=project_id,
            title=t["title"],
            reason=t.get("reason", ""),
            resonance_score=t.get("resonance_score", 0),
            visual_score=t.get("visual_score", 0),
            spread_score=t.get("spread_score", 0),
            selected=False,
        )
        db.add(topic)
        topics.append(topic)

    if project:
        project.status = "topics_generated"

    db.commit()
    for t in topics:
        db.refresh(t)
    return topics


def select_topic(db: Session, project_id: int, topic_id: int) -> Optional[GeneratedTopic]:
    """Select a topic for a project (unselect others)."""
    project = get_project(db, project_id)
    if not project:
        return None

    selected_topic = None
    for t in project.topics:
        t.selected = (t.id == topic_id)
        if t.id == topic_id:
            selected_topic = t

    db.commit()
    return selected_topic


def save_script(db: Session, project_id: int, script_data: dict) -> Script:
    """Save a script for a project."""
    project = get_project(db, project_id)
    if project:
        # Remove existing scripts
        for s in project.scripts:
            db.delete(s)

    script = Script(
        project_id=project_id,
        brief=script_data.get("brief", ""),
        script_text=script_data.get("script_text", ""),
        voiceover_text=script_data.get("voiceover_text", ""),
        title_candidates_json=script_data.get("title_candidates_json", "[]"),
        publish_copy=script_data.get("publish_copy", ""),
    )
    db.add(script)

    if project:
        project.status = "script_generated"

    db.commit()
    db.refresh(script)
    return script


def save_shots(db: Session, project_id: int, shots_data: list[dict]) -> list[Shot]:
    """Save storyboard shots for a project."""
    project = get_project(db, project_id)
    if project:
        for s in project.shots:
            db.delete(s)

    shots = []
    for s in shots_data:
        shot = Shot(
            project_id=project_id,
            index=s["index"],
            voiceover=s.get("voiceover", ""),
            visual_goal=s.get("visual_goal", ""),
            image_prompt=s.get("image_prompt", ""),
            subtitle_text=s.get("subtitle_text", ""),
            duration=s.get("duration", 5.0),
        )
        db.add(shot)
        shots.append(shot)

    if project:
        project.status = "storyboard_generated"

    db.commit()
    for s in shots:
        db.refresh(s)
    return shots
