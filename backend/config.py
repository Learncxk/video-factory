"""Configuration for Original Video Factory."""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent

# Database
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR / 'video_factory.db'}")

# LLM Provider: mock | deepseek | openai_compatible
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "mock")

# DeepSeek
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")

# OpenAI Compatible
OPENAI_COMPATIBLE_API_KEY = os.getenv("OPENAI_COMPATIBLE_API_KEY", "")
OPENAI_COMPATIBLE_BASE_URL = os.getenv("OPENAI_COMPATIBLE_BASE_URL", "")

# Workspace
WORKSPACE_DIR = Path(os.getenv("WORKSPACE_DIR", str(BASE_DIR.parent / "workspace")))

# Cost mode: draft | standard | premium
COST_MODE = os.getenv("COST_MODE", "draft")

# Ensure workspace directories exist
PROJECTS_DIR = WORKSPACE_DIR / "projects"
PROJECTS_DIR.mkdir(parents=True, exist_ok=True)
