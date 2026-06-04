"""
Designation API Routes.

INTERN 4 TASK — Implement CRUD endpoints for designations.

Base path: /api/v1/designations  (prefix applied in main.py)

Endpoints to Implement:

    GET    /designations/              → List all designations (optional dept filter)
    GET    /designations/{id}          → Get single designation by ID
    POST   /designations/              → Create new designation
    PUT    /designations/{id}          → Update designation
    DELETE /designations/{id}          → Delete designation (hard delete)

Query Parameters for GET /designations/:
    - department_id: Optional[int] — filter designations by department.
      This allows frontend to load designations for a specific department
      when filling an employee's designation dropdown.

Department Filter Example:
    GET /api/v1/designations/?department_id=3
    → Returns only designations belonging to department ID 3.

Step-by-Step Guide:

    1. Create APIRouter with prefix="/designations" and tags=["Designations"].

    2. Implement GET / with optional department_id query parameter.
       - Call service.get_all_designations(db, department_id).
       - Return success_response with the list.

    3. Implement GET /{designation_id}.

    4. Implement POST / with DesignationCreate body.
       - Return success_response with HTTP 201.

    5. Implement PUT /{designation_id} with DesignationUpdate body.

    6. Implement DELETE /{designation_id}.
       - This is a hard delete.
       - Service layer checks for employee dependencies before deleting.

Reference: app/api/department_routes.py
"""

# TODO: from fastapi import APIRouter, Depends, Query, status
# TODO: from typing import Optional
# TODO: from sqlalchemy.orm import Session
# TODO: from app.core.constants import ResponseMessages
# TODO: from app.database.session import get_db
# TODO: from app.schemas.designation_schema import DesignationCreate, DesignationUpdate
# TODO: from app.services.designation_service import DesignationService
# TODO: from app.utils.response import success_response

# TODO: router = APIRouter(prefix="/designations", tags=["Designations"])


# TODO: def get_designation_service() -> DesignationService:
#       return DesignationService()


# ── GET /designations/ ──────────────────────────────────────────────

# TODO: @router.get("/", summary="List all designations")
# def list_designations(
#     department_id: Optional[int] = Query(
#         default=None,
#         description="Filter designations by department ID",
#     ),
#     db: Session = Depends(get_db),
#     service: DesignationService = Depends(get_designation_service),
# ):
#     TODO: Call service.get_all_designations(db, department_id)
#     TODO: Return success_response with the list
#     pass


# ── GET /designations/{designation_id} ──────────────────────────────

# TODO: @router.get("/{designation_id}", summary="Get designation by ID")
# def get_designation(designation_id: int, ...):
#     pass


# ── POST /designations/ ─────────────────────────────────────────────

# TODO: @router.post("/", status_code=status.HTTP_201_CREATED, summary="Create new designation")
# def create_designation(payload: DesignationCreate, ...):
#     pass


# ── PUT /designations/{designation_id} ──────────────────────────────

# TODO: @router.put("/{designation_id}", summary="Update a designation")
# def update_designation(designation_id: int, payload: DesignationUpdate, ...):
#     pass


# ── DELETE /designations/{designation_id} ───────────────────────────

# TODO: @router.delete("/{designation_id}", summary="Delete a designation (hard delete)")
# def delete_designation(designation_id: int, ...):
#     """
#     Hard delete. The service layer will raise BadRequestException
#     if any employees are currently assigned to this designation.
#     """
#     pass
