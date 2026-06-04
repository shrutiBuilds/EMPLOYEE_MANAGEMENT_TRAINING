"""
Department Pydantic schemas.

REFERENCE IMPLEMENTATION — Three schema classes cover the full
request / response lifecycle for a resource:

    DepartmentCreate  → Used in POST body (input only, no id/timestamps)
    DepartmentUpdate  → Used in PUT body  (all fields optional for partial updates)
    DepartmentOut     → Used in responses  (full record, read-only)
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, field_validator


class DepartmentCreate(BaseModel):
    """Schema for creating a new department (POST body)."""

    department_name: str = Field(
        ...,
        min_length=2,
        max_length=100,
        examples=["Engineering"],
        description="Unique department name.",
    )
    description: Optional[str] = Field(
        default=None,
        max_length=500,
        examples=["Handles all software development activities."],
        description="Optional description of the department.",
    )

    @field_validator("department_name")
    @classmethod
    def name_must_not_be_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("department_name must not be blank or whitespace.")
        return v.strip()


class DepartmentUpdate(BaseModel):
    """Schema for updating an existing department (PUT body)."""

    department_name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100,
        description="Updated department name.",
    )
    description: Optional[str] = Field(
        default=None,
        max_length=500,
        description="Updated description.",
    )
    is_active: Optional[bool] = Field(
        default=None,
        description="Set False to deactivate the department.",
    )

    @field_validator("department_name")
    @classmethod
    def name_must_not_be_blank(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and not v.strip():
            raise ValueError("department_name must not be blank or whitespace.")
        return v.strip() if v else v


class DepartmentOut(BaseModel):
    """Schema for reading department data (response body)."""

    department_id: int
    department_name: str
    description: Optional[str]
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}
