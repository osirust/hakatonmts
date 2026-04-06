from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="GPTHUB_",
        env_file=".env",
        extra="ignore",
    )

    env: str = "dev"
    app_name: str = "GPTHub MVP API"
    database_url: str = "sqlite:///./gpthub.db"
    enable_mock_llm: bool = True

    memory_top_k: int = 5
    document_top_k: int = 5
    embedding_dimensions: int = 64

    router_model: str = "gpthub-router"
    general_model: str = "general-assistant"
    code_model: str = "code-assistant"
    vision_model: str = "vision-assistant"

    openai_base_url: str | None = None
    openai_api_key: str | None = None
    stt_base_url: str | None = None
    stt_api_key: str | None = None
    tts_base_url: str | None = None

    default_provider: str = Field(default="mock")
    demo_project_id: str = "hackathon-demo"


@lru_cache
def get_settings() -> Settings:
    return Settings()

