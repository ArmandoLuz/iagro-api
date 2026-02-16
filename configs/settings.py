from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):  # type: ignore[misc]
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # App
    APP_NAME: str = "Iagro API"
    APP_VERSION: str = "0.0.1"
    DEBUG: bool = False

    # CORS
    CORS_ORIGIN: list[str] = ["http://localhost:3000"]

    # Database
    DATABASE_URL: str = Field(...)

    # Keycloak
    KEYCLOAK_URL: str = Field(...)
    KEYCLOAK_REALM: str = Field(...)
    KEYCLOAK_CLIENT_ID: str = Field(...)
    KEYCLOAK_CLIENT_SECRET: str = Field(...)

    # Keycloak Admin (for user management)
    KEYCLOAK_ADMIN: str = Field(...)
    KEYCLOAK_ADMIN_PASSWORD: str = Field(...)
    USER_REALM_NAME: str = Field(...)


settings = Settings()
