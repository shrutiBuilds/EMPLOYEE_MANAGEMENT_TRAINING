"""
Database connection module.
Handles SQL Server connection using pyodbc and SQLAlchemy.
"""

from sqlalchemy import create_engine, event
from sqlalchemy.exc import SQLAlchemyError
from app.core.config import settings
from app.utils.logger import logger


def get_connection_string() -> str:
    """Build the SQLAlchemy connection string for SQL Server via pyodbc."""
    connection_string = (
        f"mssql+pyodbc://{settings.DB_USERNAME}:{settings.DB_PASSWORD}"
        f"@{settings.DB_SERVER}/{settings.DB_DATABASE}"
        f"?driver={settings.DB_DRIVER.replace(' ', '+')}"
        f"&TrustServerCertificate=yes"
        f"&Encrypt=yes"
    )
    return connection_string


def create_db_engine():
    """Create and return the SQLAlchemy engine."""
    try:
        connection_string = get_connection_string()
        engine = create_engine(
            connection_string,
            pool_pre_ping=True,          # Detect stale connections
            pool_size=10,                # Max persistent connections
            max_overflow=20,             # Extra connections beyond pool_size
            pool_timeout=30,             # Seconds to wait for a connection
            pool_recycle=1800,           # Recycle connections every 30 minutes
            echo=settings.DB_ECHO,       # Log SQL statements in debug mode
        )

        # Test the connection on startup
        with engine.connect() as conn:
            logger.info("Database connection established successfully.")

        return engine

    except SQLAlchemyError as e:
        logger.critical(f"Failed to connect to the database: {e}")
        raise


engine = create_db_engine()
