"""
Project Repository.

INTERN 3 TASK — Implement all database operations for projects.

Methods to Implement:

    1. get_all(db, status_filter, search) → list[Project]
       - Return all projects, optionally filtered by status and/or name search.
       - `status_filter`: Optional[str] — filter by exact status value.
       - `search`: Optional[str] — filter by project_name using .ilike().

    2. get_count(db, status_filter, search) → int
       - Return the total count with the same filters (for pagination).

    3. get_by_id(db, project_id) → Optional[Project]
       - Return a single project by primary key, or None.

    4. get_by_name(db, project_name) → Optional[Project]
       - Return a project matching the name (case-insensitive), or None.
       - Used to check uniqueness before create.

    5. create(db, payload: ProjectCreate) → Project
       - Create and commit a new Project record.

    6. update(db, project: Project, payload: ProjectUpdate) → Project
       - Apply non-None fields from payload to the project record.

    7. update_status(db, project: Project, new_status: str) → Project
       - Update only the status field and commit.
       - This is a dedicated method because status changes are a common,
         isolated operation (used by the PATCH /status endpoint).

Reference: app/repositories/department_repository.py
"""

# TODO: from typing import Optional
# TODO: from sqlalchemy.orm import Session
# TODO: from app.models.project import Project
# TODO: from app.schemas.project_schema import ProjectCreate, ProjectUpdate
# TODO: from app.utils.logger import logger


# TODO: class ProjectRepository:

#     TODO: def get_all(
#               self,
#               db: Session,
#               status_filter: Optional[str] = None,
#               search: Optional[str] = None,
#           ) -> list[Project]:
#           pass  # TODO: Implement

#     TODO: def get_count(
#               self,
#               db: Session,
#               status_filter: Optional[str] = None,
#               search: Optional[str] = None,
#           ) -> int:
#           pass  # TODO: Implement

#     TODO: def get_by_id(self, db: Session, project_id: int) -> Optional[Project]:
#           pass  # TODO: Implement

#     TODO: def get_by_name(self, db: Session, project_name: str) -> Optional[Project]:
#           pass  # TODO: Implement

#     TODO: def create(self, db: Session, payload: ProjectCreate) -> Project:
#           pass  # TODO: Implement

#     TODO: def update(
#               self, db: Session, project: Project, payload: ProjectUpdate
#           ) -> Project:
#           pass  # TODO: Implement

#     TODO: def update_status(
#               self, db: Session, project: Project, new_status: str
#           ) -> Project:
#           """
#           Update only the status field.
#           Do NOT use model_dump() here — just set project.status directly.
#           """
#           pass  # TODO: Implement
