"""
Department Service.

REFERENCE IMPLEMENTATION — Services contain all business logic.
They coordinate between the repository and the route layer.

Rules:
  * Never import Session from the route layer — receive it as a parameter.
  * Raise custom exceptions (from app.core.exceptions) for all error cases.
  * Return Pydantic response schemas — never raw ORM objects to routes.
  * Keep methods focused: one responsibility per method.
"""

from sqlalchemy.orm import Session

from app.core.constants import ResponseMessages
from app.core.exceptions import AlreadyExistsException, NotFoundException
from app.repositories.department_repository import DepartmentRepository
from app.schemas.department_schema import DepartmentCreate, DepartmentOut, DepartmentUpdate
from app.utils.logger import logger


class DepartmentService:

    def __init__(self) -> None:
        self.repo = DepartmentRepository()

    # ------------------------------------------------------------------ #
    #  Get All
    # ------------------------------------------------------------------ #

    def get_all_departments(self, db: Session) -> list[DepartmentOut]:
        """Return all active departments as a list of response schemas."""
        departments = self.repo.get_all(db, active_only=True)
        return [DepartmentOut.model_validate(d) for d in departments]

    # ------------------------------------------------------------------ #
    #  Get By ID
    # ------------------------------------------------------------------ #

    def get_department_by_id(self, db: Session, department_id: int) -> DepartmentOut:
        """
        Return a department by ID.

        Raises:
            NotFoundException: When no active department matches the given ID.
        """
        department = self.repo.get_by_id(db, department_id)
        if not department or not department.is_active:
            logger.warning(f"Department id={department_id} not found.")
            raise NotFoundException(ResponseMessages.DEPARTMENT_NOT_FOUND)
        return DepartmentOut.model_validate(department)

    # ------------------------------------------------------------------ #
    #  Create
    # ------------------------------------------------------------------ #

    def create_department(self, db: Session, payload: DepartmentCreate) -> DepartmentOut:
        """
        Create a new department.

        Business rules:
          - Department name must be unique (case-insensitive).

        Raises:
            AlreadyExistsException: When the name is already taken.
        """
        existing = self.repo.get_by_name(db, payload.department_name)
        if existing:
            logger.warning(
                f"Duplicate department name attempted: '{payload.department_name}'."
            )
            raise AlreadyExistsException(ResponseMessages.DEPARTMENT_NAME_EXISTS)

        department = self.repo.create(db, payload)
        return DepartmentOut.model_validate(department)

    # ------------------------------------------------------------------ #
    #  Update
    # ------------------------------------------------------------------ #

    def update_department(
        self, db: Session, department_id: int, payload: DepartmentUpdate
    ) -> DepartmentOut:
        """
        Update an existing department.

        Business rules:
          - Department must exist and be active.
          - If a new name is provided, it must not conflict with another department.

        Raises:
            NotFoundException:    When the department does not exist.
            AlreadyExistsException: When the new name is already taken.
        """
        department = self.repo.get_by_id(db, department_id)
        if not department or not department.is_active:
            raise NotFoundException(ResponseMessages.DEPARTMENT_NOT_FOUND)

        if payload.department_name:
            name_conflict = self.repo.get_by_name(db, payload.department_name)
            if name_conflict and name_conflict.department_id != department_id:
                raise AlreadyExistsException(ResponseMessages.DEPARTMENT_NAME_EXISTS)

        updated = self.repo.update(db, department, payload)
        return DepartmentOut.model_validate(updated)

    # ------------------------------------------------------------------ #
    #  Delete (soft)
    # ------------------------------------------------------------------ #

    def delete_department(self, db: Session, department_id: int) -> DepartmentOut:
        """
        Soft-delete a department by setting is_active = False.

        Raises:
            NotFoundException: When the department does not exist or is already inactive.
        """
        department = self.repo.get_by_id(db, department_id)
        if not department or not department.is_active:
            raise NotFoundException(ResponseMessages.DEPARTMENT_NOT_FOUND)

        deleted = self.repo.soft_delete(db, department)
        return DepartmentOut.model_validate(deleted)
