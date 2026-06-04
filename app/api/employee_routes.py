"""
Employee API Routes.

INTERN 1 TASK — Implement CRUD + paginated search endpoints.

Follow the exact same structure as department_routes.py.
Base path: /api/v1/employees  (prefix applied in main.py)

Endpoints to Implement:

    GET    /employees/           → List employees (with pagination & search)
    GET    /employees/{id}       → Get single employee by ID
    POST   /employees/           → Create new employee
    PUT    /employees/{id}       → Update employee
    DELETE /employees/{id}       → Soft-delete employee

Pagination Query Parameters (for GET /employees/):
    - page:   int = 1       (current page, 1-based)
    - limit:  int = 10      (records per page, max 100)
    - search: Optional[str] (filter by name, email, or code)

Step-by-Step Guide:

    1. Create an APIRouter with prefix="/employees" and tags=["Employees"].

    2. Create a dependency function get_employee_service() → EmployeeService.

    3. Implement GET / (list):
       - Accept page, limit, search as Query parameters.
       - Call service.get_all_employees(db, page, limit, search).
       - Return paginated_response() with the result dict.

    4. Implement GET /{employee_id}:
       - Call service.get_employee_by_id(db, employee_id).
       - Return success_response().

    5. Implement POST / (create):
       - Accept EmployeeCreate as request body.
       - Call service.create_employee(db, payload).
       - Return success_response() with HTTP 201.

    6. Implement PUT /{employee_id} (update):
       - Accept EmployeeUpdate as request body.
       - Call service.update_employee(db, employee_id, payload).
       - Return success_response().

    7. Implement DELETE /{employee_id}:
       - Call service.delete_employee(db, employee_id).
       - Return success_response().

Reference: app/api/department_routes.py
"""

# TODO: from fastapi import APIRouter, Depends, Query, status
# TODO: from typing import Optional
# TODO: from sqlalchemy.orm import Session
# TODO: from app.core.constants import ResponseMessages, Pagination
# TODO: from app.database.session import get_db
# TODO: from app.schemas.employee_schema import EmployeeCreate, EmployeeUpdate
# TODO: from app.services.employee_service import EmployeeService
# TODO: from app.utils.response import success_response, paginated_response

# TODO: router = APIRouter(prefix="/employees", tags=["Employees"])


# TODO: def get_employee_service() -> EmployeeService:
#       return EmployeeService()


# ── GET /employees/ ─────────────────────────────────────────────────

# TODO: @router.get("/", summary="List employees with pagination and search")
# def list_employees(
#     page: int = Query(default=Pagination.DEFAULT_PAGE, ge=1),
#     limit: int = Query(default=Pagination.DEFAULT_LIMIT, ge=1, le=Pagination.MAX_LIMIT),
#     search: Optional[str] = Query(default=None, description="Filter by name, email, or code"),
#     db: Session = Depends(get_db),
#     service: EmployeeService = Depends(get_employee_service),
# ):
#     TODO: Call service.get_all_employees(db, page, limit, search)
#     TODO: Return paginated_response(message, data, total, page, limit)
#     pass


# ── GET /employees/{employee_id} ────────────────────────────────────

# TODO: @router.get("/{employee_id}", summary="Get an employee by ID")
# def get_employee(employee_id: int, ...):
#     pass


# ── POST /employees/ ────────────────────────────────────────────────

# TODO: @router.post("/", status_code=status.HTTP_201_CREATED, summary="Create new employee")
# def create_employee(payload: EmployeeCreate, ...):
#     pass


# ── PUT /employees/{employee_id} ────────────────────────────────────

# TODO: @router.put("/{employee_id}", summary="Update an employee")
# def update_employee(employee_id: int, payload: EmployeeUpdate, ...):
#     pass


# ── DELETE /employees/{employee_id} ─────────────────────────────────

# TODO: @router.delete("/{employee_id}", summary="Deactivate an employee")
# def delete_employee(employee_id: int, ...):
#     pass
