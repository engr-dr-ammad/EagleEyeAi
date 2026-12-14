from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    # OpenAI
    openai_api_key: str
    openai_model: str = "gpt-4"

    # Database
    database_url: str
    redis_url: str = "redis://localhost:6379/0"
    neo4j_uri: str = "bolt://localhost:7687"
    neo4j_username: str = "neo4j"
    neo4j_password: str

    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    environment: str = "development"
    log_level: str = "INFO"

    # Compliance (enforcement first)
    require_auth_context: bool = True
    require_documentation: bool = True
    max_retention_days: int = 90
    audit_logging: bool = True

    # Research boundaries
    max_searches_per_request: int = 50
    max_results_per_search: int = 100
    timeout_seconds: int = 300

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
