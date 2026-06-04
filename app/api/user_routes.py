"""
User Authentication API Routes.

INTERN 2 TASK — Implement authentication and user management endpoints.

Base path: /api/v1/auth  (prefix applied in main.py)

Endpoints to Implement:

    POST   /auth/register        → Register a new user (public)
    POST   /auth/login           → Login and receive JWT (public)
    GET    /auth/me              → Get current user profile (protected)
    GET    /auth/users           → List all users (admin only, protected)
    DELETE /auth/users/{id}      → Deactivate a user (admin only, protected)

Protected Endpoint Pattern:

    Protected routes must validate the JWT token from the Authorization header.
    Create a dependency function get_current_user_dep() like this:

        from fastapi.security import OAuth2PasswordBearer
        from fastapi import Security

        oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

        def get_current_user_dep(
            token: str = Depends(oauth2_scheme),
            db: Session = Depends(get_db),
            service: UserService = Depends(get_user_service),
        ) -> UserOut:
            return service.get_current_user(db, token)

    Then use it in protected routes:
        current_user: UserOut = Depends(get_current_user_dep)

Admin-Only Pattern:

    Create another dependency that checks the role:

        def require_admin(current_user: UserOut = Depends(get_current_user_dep)):
            if current_user.role != UserRoles.ADMIN:
                raise ForbiddenException("Admin access required.")
            return current_user

Step-by-Step Guide:

    1. Create an APIRouter with prefix="/auth" and tags=["Authentication"].

    2. Implement POST /register:
       - Accept UserRegister body.
       - Call service.register_user().
       - Return success_response with HTTP 201.

    3. Implement POST /login:
       - Accept UserLogin body.
       - Call service.login_user().
       - Return success_response with the TokenResponse data.

    4. Implement GET /me (protected):
       - Inject get_current_user_dep.
       - Return the current user's profile.

    5. Implement GET /users (admin only):
       - Inject require_admin dependency.
       - Call service.get_all_users().

    6. Implement DELETE /users/{user_id} (admin only):
       - Inject require_admin dependency.
       - Call service.delete_user().

Reference: app/api/department_routes.py
"""

# TODO: from fastapi import APIRouter, Depends, status
# TODO: from fastapi.security import OAuth2PasswordBearer
# TODO: from sqlalchemy.orm import Session
# TODO: from app.core.constants import ResponseMessages, UserRoles
# TODO: from app.core.exceptions import ForbiddenException
# TODO: from app.database.session import get_db
# TODO: from app.schemas.user_schema import UserRegister, UserLogin, UserOut
# TODO: from app.services.user_service import UserService
# TODO: from app.utils.response import success_response

# TODO: router = APIRouter(prefix="/auth", tags=["Authentication"])
# TODO: oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


# TODO: def get_user_service() -> UserService: ...
# TODO: def get_current_user_dep(...) -> UserOut: ...
# TODO: def require_admin(...) -> UserOut: ...


# ── POST /auth/register ─────────────────────────────────────────────

# TODO: @router.post("/register", status_code=status.HTTP_201_CREATED)
# def register(payload: UserRegister, ...):
#     pass


# ── POST /auth/login ────────────────────────────────────────────────

# TODO: @router.post("/login")
# def login(payload: UserLogin, ...):
#     pass


# ── GET /auth/me ─────────────────────────────────────────────────── (protected)

# TODO: @router.get("/me")
# def get_me(current_user: UserOut = Depends(get_current_user_dep)):
#     pass


# ── GET /auth/users ──────────────────────────────────────────────── (admin)

# TODO: @router.get("/users")
# def list_users(current_user: UserOut = Depends(require_admin), ...):
#     pass


# ── DELETE /auth/users/{user_id} ─────────────────────────────────── (admin)

# TODO: @router.delete("/users/{user_id}")
# def delete_user(user_id: int, current_user: UserOut = Depends(require_admin), ...):
#     pass
