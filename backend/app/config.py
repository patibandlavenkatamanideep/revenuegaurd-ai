from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # App
    app_env: str = "development"
    log_level: str = "INFO"
    secret_key: str = Field(default="dev-secret-change-in-prod")

    # Database
    database_url: str = "postgresql+asyncpg://revenueguard:revenueguard_secret@localhost:5432/revenueguard"

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # LLM
    openai_api_key: str = ""
    anthropic_api_key: str = ""
    llm_cheap_model: str = "gpt-4o-mini"
    llm_premium_model: str = "gpt-4o"
    llm_fallback_model: str = "claude-3-5-sonnet-20241022"
    llm_premium_severity_threshold: int = 7

    # LangSmith
    langsmith_api_key: str = ""
    langsmith_project: str = "revenueguard-ai"
    langchain_tracing_v2: bool = True

    # Agent
    agent_max_concurrency: int = 10
    agent_timeout_seconds: int = 30
    human_approval_timeout_hours: int = 24


settings = Settings()
