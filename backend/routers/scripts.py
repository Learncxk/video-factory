"""Script generation and revision API routes."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import ScriptGenerateRequest, ScriptReviseRequest, ScriptOut
from ..services.project_service import get_project, save_script
from ..services.llm_service import generate_script, revise_script

router = APIRouter(prefix="/api/projects/{project_id}/script", tags=["script"])


@router.post("/generate", response_model=ScriptOut)
async def api_generate_script(
    project_id: int,
    data: ScriptGenerateRequest,
    db: Session = Depends(get_db),
):
    """Generate a full script from a selected topic."""
    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # Find the selected topic
    selected_topic = None
    for t in project.topics:
        if t.id == data.topic_id and t.selected:
            selected_topic = t
            break
        elif t.id == data.topic_id:
            selected_topic = t
            break

    if not selected_topic:
        raise HTTPException(status_code=400, detail="Topic not found. Generate topics first.")

    try:
        script_data = await generate_script(
            series_type=project.series_type,
            keywords=project.seed_keywords,
            audience=project.audience,
            angle=project.angle,
            topic_title=selected_topic.title,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Script generation failed: {str(e)}")

    # Update project topic with selected title
    project.topic = selected_topic.title

    return save_script(db, project_id, script_data)


@router.post("/revise", response_model=ScriptOut)
async def api_revise_script(
    project_id: int,
    data: ScriptReviseRequest,
    db: Session = Depends(get_db),
):
    """Revise the current script with a different style."""
    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if not project.scripts:
        raise HTTPException(status_code=400, detail="No script to revise. Generate a script first.")

    current_script = project.scripts[0]

    try:
        revised_data = await revise_script(
            script_text=current_script.script_text,
            voiceover_text=current_script.voiceover_text,
            style=data.style,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Script revision failed: {str(e)}")

    return save_script(db, project_id, revised_data)
