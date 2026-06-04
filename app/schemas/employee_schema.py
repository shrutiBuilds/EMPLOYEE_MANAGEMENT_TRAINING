"""
Employee Pydantic Schemas.

INTERN 1 TASK — Create three schemas following the same pattern as
department_schema.py (see app/schemas/department_schema.py as reference).

Required Schemas:

1. EmployeeCreate  — used in POST /employees body
   Fields:
     - employee_code : str, required, 2–20 chars, e.g. "EMP001"
     - employee_name : str, required, 2–150 chars
     - email         : EmailStr, required (use pydantic's EmailStr type)
     - mobile_no     : Optional[str], max 15 chars
     - department_id : int, required (must reference an existing department)
     - joining_date  : date, required (use Python's datetime.date type)

2. EmployeeUpdate  — used in PUT /employees/{id} body
   All fields optional (partial update pattern).
   Fields: employee_name, email, mobile_no, department_id, joining_date, is_active

3. EmployeeOut  — used in all response bodies
   Fields: All model fields including employee_id, created_at equivalent, etc.
   Must include: model_config = {"from_attributes": True}

TODO List:
    [ ] Import BaseModel, Field, field_validator, EmailStr from pydantic
    [ ] Import Optional, date from typing / datetime
    [ ] Define EmployeeCreate with all required fields and validators
    [ ] Add @field_validator on employee_code to:
          - Strip whitespace
          - Convert to uppercase (e.g., "emp001" → "EMP001")
          - Validate format: starts with "EMP" followed by digits
    [ ] Add @field_validator on email to strip and lowercase the value
    [ ] Define EmployeeUpdate with all fields as Optional
    [ ] Define EmployeeOut with from_attributes = True

Reference: app/schemas/department_schema.py
"""

# TODO: from pydantic import BaseModel, Field, field_validator, EmailStr
# TODO: from typing import Optional
# TODO: from datetime import date


# ── EmployeeCreate ──────────────────────────────────────────────────

# TODO: class EmployeeCreate(BaseModel):
#     TODO: employee_code field (str, min_length=2, max_length=20)
#
#     TODO: employee_name field (str, min_length=2, max_length=150)
#
#     TODO: email field (EmailStr type — validates email format automatically)
#
#     TODO: mobile_no field (Optional[str], max_length=15, default=None)
#
#     TODO: department_id field (int, required)
#           Hint: The service layer will validate the department actually exists.
#
#     TODO: joining_date field (date type)
#
#     TODO: @field_validator("employee_code")
#           Strip whitespace, convert to uppercase, validate starts with "EMP"


# ── EmployeeUpdate ──────────────────────────────────────────────────

# TODO: class EmployeeUpdate(BaseModel):
#     TODO: All fields from EmployeeCreate, but wrapped in Optional with default=None
#     TODO: Include is_active: Optional[bool] = None for activation/deactivation


# ── EmployeeOut ─────────────────────────────────────────────────────

# TODO: class EmployeeOut(BaseModel):
#     TODO: Include all model fields:
#           employee_id, employee_code, employee_name, email,
#           mobile_no, department_id, joining_date, is_active
#
#     TODO: model_config = {"from_attributes": True}
