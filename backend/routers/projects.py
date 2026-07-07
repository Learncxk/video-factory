"""Project CRUD and management API routes."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import ProjectCreate, ProjectUpdate, ProjectOut, ProjectDetailOut
from ..services.project_service import (
    list_projects,
    get_project_detail,
    create_project,
    update_project,
    delete_project,
)

router = APIRouter(prefix="/api/projects", tags=["projects"])


@router.post("", response_model=ProjectOut, status_code=201)
def api_create_project(data: ProjectCreate, db: Session = Depends(get_db)):
    """Create a new project."""
    return create_project(db, data)


@router.get("", response_model=list[ProjectOut])
def api_list_projects(db: Session = Depends(get_db)):
    """List all projects."""
    return list_projects(db)


@router.get("/{project_id}", response_model=ProjectDetailOut)
def api_get_project(project_id: int, db: Session = Depends(get_db)):
    """Get a single project with all related data."""
    project = get_project_detail(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.patch("/{project_id}", response_model=ProjectOut)
def api_update_project(project_id: int, data: ProjectUpdate, db: Session = Depends(get_db)):
    """Update project fields."""
    project = update_project(db, project_id, data)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.delete("/{project_id}", status_code=204)
def api_delete_project(project_id: int, db: Session = Depends(get_db)):
    """Delete a project."""
    if not delete_project(db, project_id):
        raise HTTPException(status_code=404, detail="Project not found")
