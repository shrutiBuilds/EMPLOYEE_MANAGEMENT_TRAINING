"""
Project Pydantic Schemas.

INTERN 3 TASK — Create schemas for project CRUD and status updates.

Required Schemas:

1. ProjectCreate  — used in POST /projects body
   Fields:
     - project_name        : str, required, 2–150 chars
     - project_description : Optional[str]
     - start_date          : date, required
     - end_date            : Optional[date]
     - status              : Optional[str], default="pending"

2. ProjectUpdate  — used in PUT /projects/{id} body
   All fields optional (partial update).

3. ProjectStatusUpdate  — used in PATCH /projects/{id}/status
   Fields:
     - status : str, required
       (Allowed: pending, active, on_hold, completed, cancelled)

4. ProjectOut  — used in all response bodies
   All model fields; from_attributes = True.

TODO List:
    [ ] Import BaseModel, Field, field_validator from pydantic
    [ ] Import Optional from typing
    [ ] Import date from datetime
    [ ] Import ProjectStatus from app.core.constants
    [ ] Define ProjectCreate with a cross-field validator for date range
    [ ] Add @model_validator (mode="after") to ensure end_date > start_date
    [ ] Define ProjectUpdate with all fields Optional
    [ ] Define ProjectStatusUpdate (only status field)
    [ ] Add validator to check status is in ProjectStatus.ALL
    [ ] Define ProjectOut with from_attributes = True

Date Validation Hint:
    Use @model_validator(mode="after") to access multiple fields at once:

        from pydantic import model_validator

        @model_validator(mode="after")
        def validate_dates(self) -> "ProjectCreate":
            if self.end_date and self.start_date:
                if self.end_date <= self.start_date:
                    raise ValueError("end_date must be after start_date.")
            return self

Reference: app/schemas/department_schema.py
"""

# TODO: from pydantic import BaseModel, Field, field_validator, model_validator
# TODO: from typing import Optional
# TODO: from datetime import date
# TODO: from app.core.constants import ProjectStatus


# ── ProjectCreate ───────────────────────────────────────────────────

# TODO: class ProjectCreate(BaseModel):
#     TODO: project_name field (str, min_length=2, max_length=150)
#
#     TODO: project_description field (Optional[str], default=None)
#
#     TODO: start_date field (date, required)
#
#     TODO: end_date field (Optional[date], default=None)
#
#     TODO: status field (Optional[str], default="pending")
#           Valid values are in ProjectStatus.ALL
#
#     TODO: @field_validator("status")
#           Check that the provided status is in ProjectStatus.ALL.
#
#     TODO: @model_validator(mode="after")
#           Check end_date > start_date when both are provided.


# ── ProjectUpdate ───────────────────────────────────────────────────

# TODO: class ProjectUpdate(BaseModel):
#     TODO: All fields from ProjectCreate but Optional with default=None
#     TODO: Include the same date range validator


# ── ProjectStatusUpdate ─────────────────────────────────────────────

# TODO: class ProjectStatusUpdate(BaseModel):
#     TODO: status field (str, required)
#     TODO: @field_validator("status") — check against ProjectStatus.ALL


# ── ProjectOut ──────────────────────────────────────────────────────

# TODO: class ProjectOut(BaseModel):
#     TODO: project_id, project_name, project_description,
#           start_date, end_date, status, created_at
#
#     TODO: model_config = {"from_attributes": True}
