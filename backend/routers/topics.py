"""Topic generation API routes."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import TopicGenerateRequest, TopicSelectRequest, TopicOut
from ..services.project_service import get_project, save_topics, select_topic
from ..services.llm_service import generate_topics

router = APIRouter(prefix="/api/projects/{project_id}/topics", tags=["topics"])


@router.post("/generate", response_model=list[TopicOut])
async def api_generate_topics(
    project_id: int,
    data: TopicGenerateRequest,
    db: Session = Depends(get_db),
):
    """Generate topic ideas for a project."""
    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    try:
        topics_data = await generate_topics(
            series_type=project.series_type,
            keywords=project.seed_keywords,
            audience=project.audience,
            angle=project.angle,
            count=data.count,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Topic generation failed: {str(e)}")

    return save_topics(db, project_id, topics_data)


@router.post("/select", response_model=TopicOut)
def api_select_topic(
    project_id: int,
    data: TopicSelectRequest,
    db: Session = Depends(get_db),
):
    """Select a topic for script generation."""
    topic = select_topic(db, project_id, data.topic_id)
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    return topic
