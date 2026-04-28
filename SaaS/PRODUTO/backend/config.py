from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    totvs_base_url: str = "https://api.totvs-moda.ficticio.com.br/api/v1"
    totvs_auth_url: str = "https://api.totvs-moda.ficticio.com.br/api/connect/token"
    totvs_client_id: str = ""
    totvs_client_secret: str = ""
    totvs_username: str = ""
    totvs_password: str = ""

    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/syncrohub_produto"

    jwt_secret: str = "change-me"
    jwt_expire_minutes: int = 60

    validation_cron: str = "0 6 * * *"
    validation_page_size: int = 50

    class Config:
        env_file = ".env"


@lru_cache
def get_settings() -> Settings:
    return Settings()
