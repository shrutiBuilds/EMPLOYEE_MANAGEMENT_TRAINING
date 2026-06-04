"""
User Service.

INTERN 2 TASK — Implement authentication and user management logic.

Methods to Implement:

    1. register_user(db, payload: UserRegister) → UserOut
       Business rules:
         a. Username must be unique (case-insensitive).
         b. Email must be unique.
         c. Hash the plain-text password using hash_password() from security.py.
         d. Call repo.create() with the hashed password.
       - Raise AlreadyExistsException for duplicates.

    2. login_user(db, payload: UserLogin) → TokenResponse
       Steps:
         a. Look up user by username using repo.get_by_username().
         b. Raise UnauthorizedException if user not found or inactive.
         c. Call verify_password(payload.password, user.password_hash).
         d. Raise UnauthorizedException if password does not match.
         e. Call create_access_token(subject=user.user_id, role=user.role).
         f. Return TokenResponse(access_token=..., token_type="bearer", expires_in=...).

    3. get_current_user(db, token: str) → UserOut
       Steps:
         a. Call decode_access_token(token) — this raises JWTError if invalid.
         b. Extract user_id from the decoded payload["sub"].
         c. Fetch user from repo.get_by_id().
         d. Raise UnauthorizedException if not found or inactive.
       This method is used by the auth dependency in protected routes.

    4. get_all_users(db) → list[UserOut]
       - Return all active users.
       - This endpoint should be admin-only (enforce in the route layer).

    5. delete_user(db, user_id) → UserOut
       - Soft-delete a user. Admin-only operation.

Security Reminders:
    - ALWAYS hash passwords before saving. NEVER store plain text.
    - ALWAYS use verify_password() for login — NEVER compare strings directly.
    - Catch JWTError from the jose library and raise UnauthorizedException.

Reference: app/services/department_service.py
"""

# TODO: from jose import JWTError
# TODO: from sqlalchemy.orm import Session
# TODO: from app.core.config import settings
# TODO: from app.core.constants import ResponseMessages
# TODO: from app.core.exceptions import AlreadyExistsException, NotFoundException, UnauthorizedException
# TODO: from app.core.security import hash_password, verify_password, create_access_token, decode_access_token
# TODO: from app.repositories.user_repository import UserRepository
# TODO: from app.schemas.user_schema import UserRegister, UserLogin, TokenResponse, UserOut
# TODO: from app.utils.logger import logger


# TODO: class UserService:

#     TODO: def __init__(self) -> None:
#           self.repo = UserRepository()

#     TODO: def register_user(self, db: Session, payload: UserRegister) -> UserOut:
#           """
#           Register a new user.
#           1. Check username uniqueness.
#           2. Check email uniqueness.
#           3. Hash the password.
#           4. Call repo.create() with the hash.
#           """
#           pass  # TODO: Implement

#     TODO: def login_user(self, db: Session, payload: UserLogin) -> TokenResponse:
#           """
#           Authenticate a user and return a JWT token.
#           1. Find user by username.
#           2. Verify the password against the stored hash.
#           3. Generate and return a JWT.
#           """
#           pass  # TODO: Implement

#     TODO: def get_current_user(self, db: Session, token: str) -> UserOut:
#           """
#           Validate a JWT token and return the authenticated user.
#           Used as a FastAPI dependency in protected routes.
#           """
#           pass  # TODO: Implement

#     TODO: def get_all_users(self, db: Session) -> list[UserOut]:
#           pass  # TODO: Implement

#     TODO: def delete_user(self, db: Session, user_id: int) -> UserOut:
#           pass  # TODO: Implement
