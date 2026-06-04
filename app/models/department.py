"""
Department SQLAlchemy ORM model.

REFERENCE IMPLEMENTATION — Study this model carefully before creating
your own models for Employee, User, Project, and Designation.
"""

from datetime import datetime, timezone
from sqlalchemy import Boolean, DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class Department(Base):
    """
    Represents a company department.

    Table: departments
    """

    __tablename__ = "departments"

    department_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
        comment="Auto-generated primary key.",
    )
    department_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        unique=True,
        comment="Unique department name (e.g., 'Engineering', 'HR').",
    )
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
        comment="Optional description of the department's responsibilities.",
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
        comment="Soft-delete flag. False = department is deactivated.",
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        comment="UTC timestamp when the record was first created.",
    )

    def __repr__(self) -> str:
        return (
            f"<Department id={self.department_id} name='{self.department_name}' "
            f"active={self.is_active}>"
        )
