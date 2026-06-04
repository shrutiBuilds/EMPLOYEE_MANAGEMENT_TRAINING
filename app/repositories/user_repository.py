"""
User Repository.

INTERN 2 TASK — Implement all database operations for users.

Methods to Implement:

    1. get_all(db) → list[User]
       - Return all active users, ordered by username.

    2. get_by_id(db, user_id) → Optional[User]
       - Return a single user by primary key, or None.

    3. get_by_username(db, username) → Optional[User]
       - Return a single user by username (case-insensitive), or None.
       - Used during login to find the user before password verification.

    4. get_by_email(db, email) → Optional[User]
       - Return a single user by email, or None.
       - Used to check uniqueness during registration.

    5. create(db, username, email, password_hash, role) → User
       - Create and commit a new User record.
       - Accept password_hash (NOT plain password) as a parameter.
       - Return the refreshed instance.

    6. update(db, user: User, payload: dict) → User
       - Apply a dictionary of updates to the User instance.
       - This is more flexible than schema-bound updates.

    7. soft_delete(db, user: User) → User
       - Set is_active = False, commit, refresh.

Security Note:
    - This repository NEVER hashes passwords.
    - The service layer calls hash_password() and passes the hash here.
    - This repository NEVER verifies passwords.
    - The service layer calls verify_password() after fetching the user.

Reference: app/repositories/department_repository.py
"""

# TODO: from typing import Optional
# TODO: from sqlalchemy.orm import Session
# TODO: from app.models.user import User
# TODO: from app.utils.logger import logger


# TODO: class UserRepository:

#     TODO: def get_all(self, db: Session) -> list[User]:
#           pass  # TODO: Implement

#     TODO: def get_by_id(self, db: Session, user_id: int) -> Optional[User]:
#           pass  # TODO: Implement

#     TODO: def get_by_username(self, db: Session, username: str) -> Optional[User]:
#           """Use .ilike() for case-insensitive match."""
#           pass  # TODO: Implement

#     TODO: def get_by_email(self, db: Session, email: str) -> Optional[User]:
#           pass  # TODO: Implement

#     TODO: def create(
#               self,
#               db: Session,
#               username: str,
#               email: str,
#               password_hash: str,
#               role: str = "user",
#           ) -> User:
#           """
#           Create a user. Accept password_hash, NOT the plain password.
#           """
#           pass  # TODO: Implement

#     TODO: def update(self, db: Session, user: User, update_data: dict) -> User:
#           """Apply a dict of field→value updates to the user record."""
#           pass  # TODO: Implement

#     TODO: def soft_delete(self, db: Session, user: User) -> User:
#           pass  # TODO: Implement
