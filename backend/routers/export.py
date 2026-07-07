"""Export API routes."""

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import zipfile
import tempfile
import shutil

from ..database import get_db
from ..services.project_service import get_project
from ..services.export_service import export_project

router = APIRouter(prefix="/api/projects/{project_id}/export", tags=["export"])


@router.get("")
async def api_export_project(project_id: int, db: Session = Depends(get_db)):
    """Export project as a zip file containing all assets."""
    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    try:
        export_dir = await export_project(db, project_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Export failed: {str(e)}")

    # Create a zip file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".zip") as tmp:
        zip_path = tmp.name

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for file_path in export_dir.iterdir():
            if file_path.is_file():
                zf.write(file_path, file_path.name)

    filename = f"{project.title or 'project'}_{project.id}.zip"

    return FileResponse(
        zip_path,
        media_type="application/zip",
        filename=filename,
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
