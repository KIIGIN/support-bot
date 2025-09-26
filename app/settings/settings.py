import os
from pathlib import Path

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

from app.settings.modules import (
    BotSettings, PostgresSettings, RedisSettings, LogsSettings
)

if not os.getenv("POSTGRES_USER"):
    base_dir = Path(__file__).resolve().parent.parent.parent
    env_path = base_dir / ".env"
    if env_path.exists():
        load_dotenv(env_path)


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=None,
        env_file_encoding="utf-8",
        env_nested_delimiter="_",
        env_nested_max_split=1,
    )

    bot: BotSettings
    postgres: PostgresSettings
    redis: RedisSettings
    logs: LogsSettings = LogsSettings()


settings = Settings()
