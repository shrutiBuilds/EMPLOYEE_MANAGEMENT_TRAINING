"""
Project Service.

INTERN 3 TASK — Implement business logic for project operations.

Methods to Implement:

    1. get_all_projects(db, status_filter, search, page, limit) → dict
       - Return paginated list of projects.
       - Support optional filtering by status and/or name search.
       - Result shape: {"items": [ProjectOut, ...], "total": int}

    2. get_project_by_id(db, project_id) → ProjectOut
       - Raise NotFoundException if not found.

    3. create_project(db, payload: ProjectCreate) → ProjectOut
       Business rules:
         a. Project name must be unique.
         b. end_date (if provided) must be after start_date.
            Note: The schema validator handles this, but you can double-check here.
       - Raise AlreadyExistsException for duplicate names.

    4. update_project(db, project_id, payload: ProjectUpdate) → ProjectOut
       Business rules:
         a. Project must exist.
         b. If project_name changes, verify uniqueness.
         c. Validate date range if both dates are being updated.

    5. update_project_status(db, project_id, payload: ProjectStatusUpdate) → ProjectOut
       - Only update the status field.
       - Optionally enforce valid status transitions:
           pending → active ✓
           active → on_hold ✓
           active → completed ✓
           completed → active ✗  (raise BadRequestException)
         (This rule is optional but demonstrates good service-layer validation.)

    6. delete_project(db, project_id) → dict
       - Physically delete the project (hard delete).
       - Return a confirmation message dict.

Reference: app/services/department_service.py
"""

# TODO: from typing import Optional
# TODO: from sqlalchemy.orm import Session
# TODO: from app.core.constants import ResponseMessages
# TODO: from app.core.exceptions import AlreadyExistsException, BadRequestException, NotFoundException
# TODO: from app.repositories.project_repository import ProjectRepository
# TODO: from app.schemas.project_schema import ProjectCreate, ProjectOut, ProjectStatusUpdate, ProjectUpdate
# TODO: from app.utils.logger import logger


# TODO: class ProjectService:

#     TODO: def __init__(self) -> None:
#           self.repo = ProjectRepository()

#     TODO: def get_all_projects(
#               self,
#               db: Session,
#               status_filter: Optional[str] = None,
#               search: Optional[str] = None,
#               page: int = 1,
#               limit: int = 10,
#           ) -> dict:
#           pass  # TODO: Implement

#     TODO: def get_project_by_id(self, db: Session, project_id: int) -> ProjectOut:
#           pass  # TODO: Implement

#     TODO: def create_project(self, db: Session, payload: ProjectCreate) -> ProjectOut:
#           pass  # TODO: Implement

#     TODO: def update_project(
#               self, db: Session, project_id: int, payload: ProjectUpdate
#           ) -> ProjectOut:
#           pass  # TODO: Implement

#     TODO: def update_project_status(
#               self,
#               db: Session,
#               project_id: int,
#               payload: ProjectStatusUpdate,
#           ) -> ProjectOut:
#           """
#           Optional: Enforce valid status transition rules here.
#           Example: A completed project cannot be set back to pending.
#           """
#           pass  # TODO: Implement

#     TODO: def delete_project(self, db: Session, project_id: int) -> dict:
#           """Hard delete. Return a success confirmation dict."""
#           pass  # TODO: Implement
