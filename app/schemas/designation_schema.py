"""
Designation Pydantic Schemas.

INTERN 4 TASK — Create schemas for designation CRUD.

Required Schemas:

1. DesignationCreate  — used in POST /designations body
   Fields:
     - designation_name : str, required, 2–100 chars
     - department_id    : int, required (must be a valid active department)
     - description      : Optional[str]

2. DesignationUpdate  — used in PUT /designations/{id} body
   All fields optional (partial update).

3. DesignationOut  — used in all response bodies
   All model fields; from_attributes = True.

TODO List:
    [ ] Import BaseModel, Field, field_validator from pydantic
    [ ] Import Optional from typing
    [ ] Define DesignationCreate with all required fields
    [ ] Add @field_validator on designation_name to strip and title-case it
        Example: "  senior engineer  " → "Senior Engineer"
    [ ] Define DesignationUpdate with all fields Optional
    [ ] Define DesignationOut with from_attributes = True

Business Rule (enforce in service layer, not schema):
    - The combination of (designation_name, department_id) must be unique.
    - Check this in designation_service.py before inserting.

Reference: app/schemas/department_schema.py
"""

# TODO: from pydantic import BaseModel, Field, field_validator
# TODO: from typing import Optional


# ── DesignationCreate ───────────────────────────────────────────────

# TODO: class DesignationCreate(BaseModel):
#     TODO: designation_name field (str, min_length=2, max_length=100)
#
#     TODO: department_id field (int, required)
#           The service layer will verify the department exists and is active.
#
#     TODO: description field (Optional[str], max_length=500, default=None)
#
#     TODO: @field_validator("designation_name")
#           Strip whitespace and apply .title() case.
#           Example: "  senior engineer  " → "Senior Engineer"


# ── DesignationUpdate ───────────────────────────────────────────────

# TODO: class DesignationUpdate(BaseModel):
#     TODO: All fields from DesignationCreate but Optional with default=None
#     TODO: Apply the same name validator if designation_name is provided


# ── DesignationOut ──────────────────────────────────────────────────

# TODO: class DesignationOut(BaseModel):
#     TODO: designation_id (int)
#     TODO: designation_name (str)
#     TODO: department_id (int)
#     TODO: description (Optional[str])
#
#     TODO: model_config = {"from_attributes": True}
