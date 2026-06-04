"""
Application configuration.
Reads settings from environment variables / .env file.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # ------------------------------------------------------------------ #
    #  Application
    # ------------------------------------------------------------------ #
    APP_NAME: str = "Employee Management System"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = (
        "A training project demonstrating FastAPI best practices "
        "with SQLAlchemy and SQL Server."
    )
    DEBUG: bool = False

    # ------------------------------------------------------------------ #
    #  Database
    # ------------------------------------------------------------------ #
    DB_SERVER: str
    DB_DATABASE: str
    DB_USERNAME: str
    DB_PASSWORD: str
    DB_DRIVER: str = "ODBC Driver 17 for SQL Server"
    DB_ECHO: bool = False          # Set True to log all SQL queries

    # ------------------------------------------------------------------ #
    #  JWT / Security
    # ------------------------------------------------------------------ #
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # ------------------------------------------------------------------ #
    #  API
    # ------------------------------------------------------------------ #
    API_V1_PREFIX: str = "/api/v1"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
    )


settings = Settings()  # type: ignore[call-arg]
