# app/config.py
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    notes_file: str = "notes.json"
    openai_api_key: str | None = None

    class Config:
        env_file = ".env"


settings = Settings()
