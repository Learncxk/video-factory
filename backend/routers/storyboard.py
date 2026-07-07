"""Storyboard generation API routes."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import StoryboardGenerateRequest, ShotOut
from ..services.project_service import get_project, save_shots
from ..services.llm_service import generate_storyboard

router = APIRouter(prefix="/api/projects/{project_id}/storyboard", tags=["storyboard"])


@router.post("/generate", response_model=list[ShotOut])
async def api_generate_storyboard(
    project_id: int,
    data: StoryboardGenerateRequest,
    db: Session = Depends(get_db),
):
    """Generate storyboard shots from the current script."""
    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if not project.scripts:
        raise HTTPException(status_code=400, detail="No script found. Generate a script first.")

    script = project.scripts[0]

    try:
        shots_data = await generate_storyboard(
            script_text=script.script_text,
            voiceover_text=script.voiceover_text,
            style=data.style,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Storyboard generation failed: {str(e)}")

    return save_shots(db, project_id, shots_data)
