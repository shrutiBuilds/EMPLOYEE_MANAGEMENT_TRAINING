"""
Department API Routes.

REFERENCE IMPLEMENTATION — Every route follows this pattern:
  1. Declare the endpoint with the correct HTTP method and path.
  2. Inject dependencies (db session, service) via FastAPI Depends().
  3. Call the service method — never the repository directly.
  4. Wrap the result in a standard response helper.
  5. Let exceptions bubble up to the global exception handler in main.py.

Base path: /api/v1/departments  (prefix applied in main.py)
"""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.constants import ResponseMessages
from app.database.session import get_db
from app.schemas.department_schema import DepartmentCreate, DepartmentOut, DepartmentUpdate
from app.services.department_service import DepartmentService
from app.utils.response import error_response, success_response

router = APIRouter(
    prefix="/departments",
    tags=["Departments"],
)


def get_department_service() -> DepartmentService:
    """Dependency that provides a DepartmentService instance."""
    return DepartmentService()


# ------------------------------------------------------------------ #
#  GET /departments
# ------------------------------------------------------------------ #

@router.get(
    "/",
    summary="List all active departments",
    response_description="A list of all active departments.",
    status_code=status.HTTP_200_OK,
)
def list_departments(
    db: Session = Depends(get_db),
    service: DepartmentService = Depends(get_department_service),
):
    """
    Retrieve all active departments.

    - Returns an empty list when no departments exist.
    - Only returns departments where `is_active = True`.
    """
    departments = service.get_all_departments(db)
    data = [dept.model_dump() for dept in departments]
    return success_response(
        message=ResponseMessages.SUCCESS,
        data=data,
    )


# ------------------------------------------------------------------ #
#  GET /departments/{department_id}
# ------------------------------------------------------------------ #

@router.get(
    "/{department_id}",
    summary="Get a department by ID",
    response_description="Department details.",
    status_code=status.HTTP_200_OK,
)
def get_department(
    department_id: int,
    db: Session = Depends(get_db),
    service: DepartmentService = Depends(get_department_service),
):
    """
    Retrieve a single department by its ID.

    - Returns **404** when the department is not found or is inactive.
    """
    department = service.get_department_by_id(db, department_id)
    return success_response(
        message=ResponseMessages.SUCCESS,
        data=department.model_dump(),
    )


# ------------------------------------------------------------------ #
#  POST /departments
# ------------------------------------------------------------------ #

@router.post(
    "/",
    summary="Create a new department",
    response_description="The newly created department.",
    status_code=status.HTTP_201_CREATED,
)
def create_department(
    payload: DepartmentCreate,
    db: Session = Depends(get_db),
    service: DepartmentService = Depends(get_department_service),
):
    """
    Create a new department.

    - Returns **409** when a department with the same name already exists.
    """
    department = service.create_department(db, payload)
    return success_response(
        message=ResponseMessages.DEPARTMENT_CREATED,
        data=department.model_dump(),
        status_code=status.HTTP_201_CREATED,
    )


# ------------------------------------------------------------------ #
#  PUT /departments/{department_id}
# ------------------------------------------------------------------ #

@router.put(
    "/{department_id}",
    summary="Update a department",
    response_description="The updated department.",
    status_code=status.HTTP_200_OK,
)
def update_department(
    department_id: int,
    payload: DepartmentUpdate,
    db: Session = Depends(get_db),
    service: DepartmentService = Depends(get_department_service),
):
    """
    Update one or more fields of an existing department.

    - Supports **partial updates** — only include fields you want to change.
    - Returns **404** when the department is not found.
    - Returns **409** when the new name conflicts with an existing department.
    """
    department = service.update_department(db, department_id, payload)
    return success_response(
        message=ResponseMessages.DEPARTMENT_UPDATED,
        data=department.model_dump(),
    )


# ------------------------------------------------------------------ #
#  DELETE /departments/{department_id}
# ------------------------------------------------------------------ #

@router.delete(
    "/{department_id}",
    summary="Deactivate a department",
    response_description="The deactivated department.",
    status_code=status.HTTP_200_OK,
)
def delete_department(
    department_id: int,
    db: Session = Depends(get_db),
    service: DepartmentService = Depends(get_department_service),
):
    """
    Soft-delete a department by setting `is_active = False`.

    The record is **not physically removed** from the database.
    This preserves referential integrity with Employee records.

    - Returns **404** when the department is not found or already inactive.
    """
    department = service.delete_department(db, department_id)
    return success_response(
        message=ResponseMessages.DEPARTMENT_DELETED,
        data=department.model_dump(),
    )
