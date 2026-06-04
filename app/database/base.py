"""
SQLAlchemy declarative base.
All ORM models must inherit from Base.
"""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """
    Central declarative base class.

    All SQLAlchemy models in this project must inherit from this class:

        class Department(Base):
            __tablename__ = "departments"
            ...

    This enables:
        - Alembic migrations (autogenerate compares against this metadata)
        - Consistent table naming conventions
        - Shared base functionality across all models
    """
    pass
