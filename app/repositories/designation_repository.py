"""
Designation Repository.

INTERN 4 TASK — Implement all database operations for designations.

Methods to Implement:

    1. get_all(db, department_id) → list[Designation]
       - Return all designations.
       - `department_id`: Optional[int] — if provided, filter to that department only.

    2. get_by_id(db, designation_id) → Optional[Designation]
       - Return a single designation by primary key, or None.

    3. get_by_name_and_department(db, name, department_id) → Optional[Designation]
       - Return a designation matching both name (case-insensitive) and department_id.
       - Used to enforce the unique constraint (name + department).

    4. create(db, payload: DesignationCreate) → Designation
       - Create and commit a new Designation record.

    5. update(db, designation: Designation, payload: DesignationUpdate) → Designation
       - Apply non-None fields from payload onto the Designation ORM instance.

    6. delete(db, designation: Designation) → None
       - Physically delete the designation from the database (hard delete).
       - Designations have no soft-delete; they are either in use or removed.
       - Check if any employees reference this designation before deleting
         (handle this check in the service layer, not here).

Design Note on Soft vs Hard Delete:
    Departments use soft delete (is_active) because employees reference them.
    Designations use hard delete because they are referenced only at the
    point of employee assignment — verify no dependencies in the service layer.

Reference: app/repositories/department_repository.py
"""

# TODO: from typing import Optional
# TODO: from sqlalchemy.orm import Session
# TODO: from app.models.designation import Designation
# TODO: from app.schemas.designation_schema import DesignationCreate, DesignationUpdate
# TODO: from app.utils.logger import logger


# TODO: class DesignationRepository:

#     TODO: def get_all(
#               self,
#               db: Session,
#               department_id: Optional[int] = None,
#           ) -> list[Designation]:
#           """Return all designations, optionally filtered by department."""
#           pass  # TODO: Implement

#     TODO: def get_by_id(
#               self, db: Session, designation_id: int
#           ) -> Optional[Designation]:
#           pass  # TODO: Implement

#     TODO: def get_by_name_and_department(
#               self, db: Session, name: str, department_id: int
#           ) -> Optional[Designation]:
#           """Case-insensitive name match within the same department."""
#           pass  # TODO: Implement

#     TODO: def create(self, db: Session, payload: DesignationCreate) -> Designation:
#           pass  # TODO: Implement

#     TODO: def update(
#               self,
#               db: Session,
#               designation: Designation,
#               payload: DesignationUpdate,
#           ) -> Designation:
#           pass  # TODO: Implement

#     TODO: def delete(self, db: Session, designation: Designation) -> None:
#           """
#           Hard delete — physically remove the record.
#           The service layer must first ensure no employees use this designation.
#           """
#           pass  # TODO: Implement
