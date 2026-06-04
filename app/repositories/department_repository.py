"""
Department Repository.

REFERENCE IMPLEMENTATION — The repository layer is the ONLY place
that talks directly to the database. It receives a SQLAlchemy Session,
runs ORM queries, and returns ORM model instances or None.

Rules:
  * No business logic here — that belongs in the service layer.
  * No HTTP knowledge — raise Python exceptions, not HTTPException.
  * Every public method accepts `db: Session` as the first argument.
"""

from typing import Optional
from sqlalchemy.orm import Session

from app.models.department import Department
from app.schemas.department_schema import DepartmentCreate, DepartmentUpdate
from app.utils.logger import logger


class DepartmentRepository:

    # ------------------------------------------------------------------ #
    #  Read
    # ------------------------------------------------------------------ #

    def get_all(self, db: Session, active_only: bool = True) -> list[Department]:
        """Return all departments, optionally filtering to active ones only."""
        query = db.query(Department)
        if active_only:
            query = query.filter(Department.is_active == True)  # noqa: E712
        departments = query.order_by(Department.department_name).all()
        logger.debug(f"Fetched {len(departments)} departments (active_only={active_only}).")
        return departments

    def get_by_id(self, db: Session, department_id: int) -> Optional[Department]:
        """Return a single department by primary key, or None."""
        dept = db.query(Department).filter(
            Department.department_id == department_id
        ).first()
        logger.debug(f"get_by_id({department_id}) → {'found' if dept else 'not found'}.")
        return dept

    def get_by_name(self, db: Session, name: str) -> Optional[Department]:
        """Return a department matching the given name (case-insensitive), or None."""
        return db.query(Department).filter(
            Department.department_name.ilike(name)
        ).first()

    # ------------------------------------------------------------------ #
    #  Create
    # ------------------------------------------------------------------ #

    def create(self, db: Session, payload: DepartmentCreate) -> Department:
        """Persist a new department and return the saved instance."""
        department = Department(
            department_name=payload.department_name,
            description=payload.description,
        )
        db.add(department)
        db.commit()
        db.refresh(department)
        logger.info(f"Department created: id={department.department_id} name='{department.department_name}'.")
        return department

    # ------------------------------------------------------------------ #
    #  Update
    # ------------------------------------------------------------------ #

    def update(
        self, db: Session, department: Department, payload: DepartmentUpdate
    ) -> Department:
        """Apply non-None fields from payload onto the department record."""
        update_data = payload.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(department, field, value)
        db.commit()
        db.refresh(department)
        logger.info(f"Department updated: id={department.department_id}.")
        return department

    # ------------------------------------------------------------------ #
    #  Delete (soft)
    # ------------------------------------------------------------------ #

    def soft_delete(self, db: Session, department: Department) -> Department:
        """Mark a department as inactive (soft delete)."""
        department.is_active = False
        db.commit()
        db.refresh(department)
        logger.info(f"Department soft-deleted: id={department.department_id}.")
        return department
