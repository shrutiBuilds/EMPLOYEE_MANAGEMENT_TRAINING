"""
Project SQLAlchemy ORM Model.

INTERN 3 TASK — Implement this model for project management.

Steps:
    1. Import Base, required SQLAlchemy types, Mapped, mapped_column.
    2. Define the Project class with all required fields.
    3. Use the Date type for start_date and end_date.
    4. The status field should use a String column — validate allowed
       values in the Pydantic schema, NOT at the model level.

Required Fields:
    - project_id          : Integer, primary key, auto-increment
    - project_name        : String(150), not nullable, unique
    - project_description : Text, nullable
    - start_date          : Date, not nullable
    - end_date            : Date, nullable (project may be open-ended)
    - status              : String(20), not nullable, default="pending"
                            (Allowed values: pending, active, on_hold, completed, cancelled)
                            See app.core.constants.ProjectStatus for constants.
    - created_at          : DateTime, auto-set to UTC now

Validation Hint:
    - Add a validator in the Pydantic schema (project_schema.py) to ensure
      end_date is after start_date when both are provided.

Reference: app/models/department.py
"""

# TODO: Import Base from app.database.base
# TODO: Import required SQLAlchemy types (Integer, String, Text, Date, DateTime, Boolean)
# TODO: Import Mapped, mapped_column from sqlalchemy.orm
# TODO: Import datetime, timezone from datetime module

# TODO: Define the Project class inheriting from Base
# class Project(Base):
#     __tablename__ = "projects"
#
#     TODO: Add project_id (Integer, primary_key=True, autoincrement=True)
#
#     TODO: Add project_name (String(150), unique=True, nullable=False)
#
#     TODO: Add project_description (Text, nullable=True)
#
#     TODO: Add start_date (Date, nullable=False)
#
#     TODO: Add end_date (Date, nullable=True)
#           Tip: End date can be null for ongoing projects.
#
#     TODO: Add status (String(20), nullable=False, default="pending")
#           Valid values from ProjectStatus: pending, active, on_hold, completed, cancelled
#
#     TODO: Add created_at (DateTime, default=lambda: datetime.now(timezone.utc))
#
#     TODO: Define __repr__ method
#           Example: f"<Project id={self.project_id} name='{self.project_name}' status='{self.status}'>"
