from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    json_api: str
    notes_file: str = "notes.json"
    openai_api_key: str | None = None
    database_url: str = ""
    timeout: float

    model_config = SettingsConfigDict(
        env_file=Path(__file__).parent.parent / ".env",
    )


settings = Settings()  # type: ignore[call-arg]  # json_api is loaded from env/.env
