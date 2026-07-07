"""FastAPI application entry point for Original Video Factory."""

import sys
from pathlib import Path

# Ensure the backend package is importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from backend.database import init_db
from backend.routers import projects, topics, scripts, storyboard, export

app = FastAPI(
    title="Original Video Factory",
    description="一站式原创短视频内容生产平台",
    version="1.0.0",
)

# CORS — allow frontend dev server and deployed backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    """Initialize database on startup."""
    init_db()


# Register API routers
app.include_router(projects.router)
app.include_router(topics.router)
app.include_router(scripts.router)
app.include_router(storyboard.router)
app.include_router(export.router)


@app.get("/api/health")
def health_check():
    """Health check endpoint."""
    return {"status": "ok", "app": "Original Video Factory"}


# Serve built frontend in production
frontend_dist = Path(__file__).resolve().parent.parent / "frontend" / "dist"
if frontend_dist.exists():
    app.mount("/", StaticFiles(directory=str(frontend_dist), html=True), name="frontend")
