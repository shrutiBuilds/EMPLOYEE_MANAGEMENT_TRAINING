"""
Database session management.
Provides the session factory and dependency-injection helper.
"""

from typing import Generator
from sqlalchemy.orm import sessionmaker, Session
from app.database.connection import engine


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


def get_db() -> Generator[Session, None, None]:
    """
    FastAPI dependency that yields a database session per request,
    then closes it automatically when the request completes.

    Usage:
        @router.get("/example")
        def read_example(db: Session = Depends(get_db)):
            ...
    """
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()
