from __future__ import annotations

from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="URL_PARSER_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
    base_dir: Path = Field(default_factory=lambda: Path(__file__).parent.parent)

    data_file: Path = Field(default_factory=lambda: Path(__file__).parent.parent / "messages_to_parse.dat")
    
    logs: Path = Field(default_factory=lambda: Path(__file__).parent.parent / "logs")

    log_level: str = "INFO"

    requests_timeout: int = 10

    user_agent: str = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"

    workers: int = 32

settings = Settings()
