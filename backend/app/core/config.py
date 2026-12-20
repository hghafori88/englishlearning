from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "English Learning API"
    app_version: str = "0.1.0"
    environment: str = "local"
    database_url: str = (
        "postgresql+asyncpg://englishlearning:dev-only-change-me"
        "@localhost:5432/englishlearning"
    )
    cors_origins: str = "http://localhost:5173,http://localhost:4173,http://localhost:4180,http://127.0.0.1:4173,http://127.0.0.1:4180"
    phone_lookup_hmac_key: str | None = None
    phone_encryption_key: str | None = None
    otp_hash_pepper: str | None = None
    session_hash_pepper: str | None = None
    admin_session_hash_pepper: str | None = None
    groq_api_key: str | None = None
    groq_model: str = "openai/gpt-oss-20b"
    groq_timeout_seconds: float = 12.0

    model_config = SettingsConfigDict(
        env_file=".env",
        env_ignore_empty=True,
        extra="ignore",
    )

    @property
    def allowed_origins(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
