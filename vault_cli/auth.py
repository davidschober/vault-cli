import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional
from platformdirs import user_config_dir

def get_config_dir() -> str:
    """Return the platform-specific user configuration directory."""
    return user_config_dir("vault-cli", appauthor=False)

def get_config_path() -> str:
    """Return the path to the global config file."""
    return os.path.join(get_config_dir(), "config.env")

class Settings(BaseSettings):
    vault_api_key: str = "your_api_key_here"
    vault_api_url: str = "https://vault.archive-it.org/api/v1"

    # Priority: Env Var > Local .env > Global config.env
    model_config = SettingsConfigDict(
        env_file=[".env", get_config_path()],
        env_file_encoding="utf-8", 
        extra="ignore"
    )

settings = Settings()

def get_auth_header() -> dict:
    return {"X-API-Key": settings.vault_api_key}
