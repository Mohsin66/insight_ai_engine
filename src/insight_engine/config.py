"""Application configuration, loaded from environment variables."""

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """Typed application settings, read from the environment or a .env file."""

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # --- LLM (Ollama, local) ---
    ollama_base_url: str = "http://localhost:11434"
    llm_model: str = "qwen2.5:7b"
    llm_fast_model: str = "llama3.2:3b"
    embedding_model: str = "nomic-embed-text"
    llm_temperature: float = Field(default=0.0, ge=0.0, le=2.0)

    # --- Workflow limits (every loop must be bounded) ---
    max_sub_questions: int = Field(default=4, ge=1, le=10)
    max_revisions: int = Field(default=3, ge=0, le=5)
    search_results_per_query: int = Field(default=4, ge=1, le=10)

    # --- External services ---
    tavily_api_key: str | None = None

    # --- Observability ---
    langsmith_tracing: bool = False
    langsmith_api_key: str | None = None
    langsmith_project: str = "insight-engine"

    # --- Runtime ---
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    data_dir: Path = PROJECT_ROOT / "data"
    reports_dir: Path = PROJECT_ROOT / "reports"


@lru_cache
def get_settings() -> Settings:
    """Return the singleton Settings instance, built on first use."""
    return Settings()