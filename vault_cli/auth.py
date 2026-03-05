from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    vault_api_key: str = "your_api_key_here"
    vault_api_url: str = "https://vault.archive-it.org/api/v1"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()

def get_auth_header() -> dict:
    return {"X-API-Key": settings.vault_api_key}
