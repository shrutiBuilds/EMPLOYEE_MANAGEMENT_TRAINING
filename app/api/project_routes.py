"""
Project API Routes.

INTERN 3 TASK — Implement CRUD + status update endpoints for projects.

Base path: /api/v1/projects  (prefix applied in main.py)

Endpoints to Implement:

    GET    /projects/                     → List projects (with optional filters)
    GET    /projects/{id}                 → Get single project by ID
    POST   /projects/                     → Create new project
    PUT    /projects/{id}                 → Update project
    PATCH  /projects/{id}/status          → Update project status only
    DELETE /projects/{id}                 → Delete project (hard delete)

Query Parameters for GET /projects/:
    - status:  Optional[str]  Filter by project status
    - search:  Optional[str]  Filter by project name
    - page:    int = 1
    - limit:   int = 10

The PATCH /status Endpoint:
    This is a partial update endpoint — it only changes the status field.
    It accepts a ProjectStatusUpdate schema (just the status field).
    Use HTTP PATCH for partial updates, not PUT.

    Example request:
        PATCH /api/v1/projects/5/status
        Body: {"status": "completed"}

Step-by-Step Guide:

    1. Create APIRouter with prefix="/projects" and tags=["Projects"].

    2. Implement GET / with query params: status, search, page, limit.
       - Return paginated_response.

    3. Implement GET /{project_id}.

    4. Implement POST / with ProjectCreate body.

    5. Implement PUT /{project_id} with ProjectUpdate body.

    6. Implement PATCH /{project_id}/status with ProjectStatusUpdate body.
       - Note: This route must be defined BEFORE GET /{project_id} to avoid
         FastAPI matching "/status" as the {project_id} path parameter.
       - Return success_response with the updated project.

    7. Implement DELETE /{project_id}.
       - This is a hard delete (no soft delete for projects).

Reference: app/api/department_routes.py
"""

# TODO: from fastapi import APIRouter, Depends, Query, status
# TODO: from typing import Optional
# TODO: from sqlalchemy.orm import Session
# TODO: from app.core.constants import ResponseMessages, Pagination, ProjectStatus
# TODO: from app.database.session import get_db
# TODO: from app.schemas.project_schema import ProjectCreate, ProjectUpdate, ProjectStatusUpdate
# TODO: from app.services.project_service import ProjectService
# TODO: from app.utils.response import success_response, paginated_response

# TODO: router = APIRouter(prefix="/projects", tags=["Projects"])


# TODO: def get_project_service() -> ProjectService:
#       return ProjectService()


# ── GET /projects/ ──────────────────────────────────────────────────

# TODO: @router.get("/", summary="List projects with filters and pagination")
# def list_projects(
#     status: Optional[str] = Query(default=None, description=f"Filter by status: {ProjectStatus.ALL}"),
#     search: Optional[str] = Query(default=None),
#     page: int = Query(default=Pagination.DEFAULT_PAGE, ge=1),
#     limit: int = Query(default=Pagination.DEFAULT_LIMIT, ge=1, le=Pagination.MAX_LIMIT),
#     ...
# ):
#     pass


# ── GET /projects/{project_id} ──────────────────────────────────────

# TODO: @router.get("/{project_id}", summary="Get project by ID")
# def get_project(project_id: int, ...):
#     pass


# ── POST /projects/ ─────────────────────────────────────────────────

# TODO: @router.post("/", status_code=status.HTTP_201_CREATED, summary="Create new project")
# def create_project(payload: ProjectCreate, ...):
#     pass


# ── PUT /projects/{project_id} ──────────────────────────────────────

# TODO: @router.put("/{project_id}", summary="Update a project")
# def update_project(project_id: int, payload: ProjectUpdate, ...):
#     pass


# ── PATCH /projects/{project_id}/status ─────────────────────────────

# TODO: @router.patch("/{project_id}/status", summary="Update project status only")
# def update_project_status(project_id: int, payload: ProjectStatusUpdate, ...):
#     """
#     Partial update — only changes the status field.
#     Use PATCH for partial updates, not PUT.
#     """
#     pass


# ── DELETE /projects/{project_id} ───────────────────────────────────

# TODO: @router.delete("/{project_id}", summary="Delete a project (hard delete)")
# def delete_project(project_id: int, ...):
#     pass
