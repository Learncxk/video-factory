"""SQLAlchemy models for Original Video Factory."""

from datetime import datetime

from sqlalchemy import Column, Integer, String, Text, Float, Boolean, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship

from .database import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), default="")
    series_type = Column(String(50), nullable=False)  # personality_manual | fate_clinic | reverse_shuangwen | human_observation
    seed_keywords = Column(String(500), default="")
    topic = Column(String(500), default="")
    audience = Column(String(500), default="")
    angle = Column(String(500), default="")
    status = Column(String(50), default="draft")  # draft | topics_generated | script_generated | storyboard_generated | exported
    cost_mode = Column(String(20), default="draft")  # draft | standard | premium
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    topics = relationship("GeneratedTopic", back_populates="project", cascade="all, delete-orphan")
    scripts = relationship("Script", back_populates="project", cascade="all, delete-orphan")
    shots = relationship("Shot", back_populates="project", cascade="all, delete-orphan")
    assets = relationship("Asset", back_populates="project", cascade="all, delete-orphan")


class GeneratedTopic(Base):
    __tablename__ = "generated_topics"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    title = Column(String(500), nullable=False)
    reason = Column(Text, default="")
    resonance_score = Column(Integer, default=0)
    visual_score = Column(Integer, default=0)
    spread_score = Column(Integer, default=0)
    selected = Column(Boolean, default=False)

    project = relationship("Project", back_populates="topics")


class Script(Base):
    __tablename__ = "scripts"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    brief = Column(Text, default="")
    script_text = Column(Text, default="")
    voiceover_text = Column(Text, default="")
    title_candidates_json = Column(Text, default="[]")
    publish_copy = Column(Text, default="")

    project = relationship("Project", back_populates="scripts")


class Shot(Base):
    __tablename__ = "shots"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    index = Column(Integer, nullable=False)
    voiceover = Column(Text, default="")
    visual_goal = Column(Text, default="")
    image_prompt = Column(Text, default="")
    subtitle_text = Column(Text, default="")
    duration = Column(Float, default=5.0)

    project = relationship("Project", back_populates="shots")


class Asset(Base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    type = Column(String(50), nullable=False)  # image | audio | video
    provider = Column(String(50), default="")
    path = Column(String(500), default="")
    metadata_json = Column(Text, default="{}")
    cost_estimate = Column(Float, default=0.0)

    project = relationship("Project", back_populates="assets")
