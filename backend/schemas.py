"""Pydantic schemas for Original Video Factory API."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


# ── Project ──

class ProjectCreate(BaseModel):
    title: str = ""
    series_type: str = Field(..., pattern="^(personality_manual|fate_clinic|reverse_shuangwen|human_observation)$")
    seed_keywords: str = ""
    audience: str = ""
    angle: str = ""
    cost_mode: str = "draft"


class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    seed_keywords: Optional[str] = None
    topic: Optional[str] = None
    audience: Optional[str] = None
    angle: Optional[str] = None
    status: Optional[str] = None


class ProjectOut(BaseModel):
    id: int
    title: str
    series_type: str
    seed_keywords: str
    topic: str
    audience: str
    angle: str
    status: str
    cost_mode: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ── Topic ──

class TopicGenerateRequest(BaseModel):
    count: int = 6


class TopicOut(BaseModel):
    id: int
    project_id: int
    title: str
    reason: str
    resonance_score: int
    visual_score: int
    spread_score: int
    selected: bool

    class Config:
        from_attributes = True


class TopicSelectRequest(BaseModel):
    topic_id: int


# ── Script ──

class ScriptGenerateRequest(BaseModel):
    topic_id: int


class ScriptReviseRequest(BaseModel):
    style: str = Field(..., pattern="^(cooler|more_literary|sharper|gentler|less_inspirational|more_daily_life)$")


class ScriptOut(BaseModel):
    id: int
    project_id: int
    brief: str
    script_text: str
    voiceover_text: str
    title_candidates_json: str
    publish_copy: str

    class Config:
        from_attributes = True


# ── Shot / Storyboard ──

class ShotOut(BaseModel):
    id: int
    project_id: int
    index: int
    voiceover: str
    visual_goal: str
    image_prompt: str
    subtitle_text: str
    duration: float

    class Config:
        from_attributes = True


class StoryboardGenerateRequest(BaseModel):
    style: str = "现实主义电影感"


# ── Project Detail (with nested data) ──

class ProjectDetailOut(ProjectOut):
    topics: list[TopicOut] = []
    scripts: list[ScriptOut] = []
    shots: list[ShotOut] = []
