"""
Designation Service.

INTERN 4 TASK — Implement business logic for designation operations.

Methods to Implement:

    1. get_all_designations(db, department_id) → list[DesignationOut]
       - Return all designations, optionally filtered by department.
       - Call repo.get_all(db, department_id).

    2. get_designation_by_id(db, designation_id) → DesignationOut
       - Raise NotFoundException if not found.

    3. create_designation(db, payload: DesignationCreate) → DesignationOut
       Business rules:
         a. Verify the department_id refers to an active department.
            Use DepartmentRepository.get_by_id() for this.
         b. Check uniqueness of (designation_name, department_id) combination.
            A designation_name can repeat across departments, but not within one.
       - Raise NotFoundException for invalid department_id.
       - Raise AlreadyExistsException for duplicate (name + department).

    4. update_designation(db, designation_id, payload: DesignationUpdate) → DesignationOut
       Business rules:
         a. Designation must exist.
         b. If department_id changes, verify the new department is active.
         c. If name or department_id changes, re-check uniqueness constraint.

    5. delete_designation(db, designation_id) → dict
       Business rules:
         a. Designation must exist.
         b. (Recommended) Check if any Employee records reference this designation_id.
            If yes, raise BadRequestException with a clear message.
            This prevents orphaned employee records.
       - Call repo.delete() for a hard delete.
       - Return a success confirmation dict.

Reference: app/services/department_service.py
"""

# TODO: from sqlalchemy.orm import Session
# TODO: from typing import Optional
# TODO: from app.core.constants import ResponseMessages
# TODO: from app.core.exceptions import AlreadyExistsException, BadRequestException, NotFoundException
# TODO: from app.repositories.designation_repository import DesignationRepository
# TODO: from app.repositories.department_repository import DepartmentRepository
# TODO: from app.schemas.designation_schema import DesignationCreate, DesignationOut, DesignationUpdate
# TODO: from app.utils.logger import logger


# TODO: class DesignationService:

#     TODO: def __init__(self) -> None:
#           self.repo = DesignationRepository()
#           self.dept_repo = DepartmentRepository()
#           # dept_repo is needed to validate department_id references.

#     TODO: def get_all_designations(
#               self,
#               db: Session,
#               department_id: Optional[int] = None,
#           ) -> list[DesignationOut]:
#           pass  # TODO: Implement

#     TODO: def get_designation_by_id(
#               self, db: Session, designation_id: int
#           ) -> DesignationOut:
#           pass  # TODO: Implement

#     TODO: def create_designation(
#               self, db: Session, payload: DesignationCreate
#           ) -> DesignationOut:
#           """
#           Validate:
#               1. Department exists and is active.
#               2. (designation_name, department_id) combination is unique.
#           Then call repo.create().
#           """
#           pass  # TODO: Implement

#     TODO: def update_designation(
#               self,
#               db: Session,
#               designation_id: int,
#               payload: DesignationUpdate,
#           ) -> DesignationOut:
#           pass  # TODO: Implement

#     TODO: def delete_designation(self, db: Session, designation_id: int) -> dict:
#           """
#           Hard delete.
#           Recommended: check that no employees reference this designation first.
#           """
#           pass  # TODO: Implement
