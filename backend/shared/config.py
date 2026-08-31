import os
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Portal de Indicadores Metropolitanos"
    VERSION: str = "1.0.0"
    API_V1_PREFIX: str = "/api/v1"

    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://usuario:password@localhost:5432/portal_indicadores"
    )

    SECRET_KEY: str = os.getenv("SECRET_KEY", "changeme-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    REDIS_URL: Optional[str] = os.getenv("REDIS_URL", None)

    CORS_ORIGINS: list[str] = ["http://localhost:3000", "http://localhost:5173"]

    DIAS_VIGENCIA_ADVERTENCIA: int = 45

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
