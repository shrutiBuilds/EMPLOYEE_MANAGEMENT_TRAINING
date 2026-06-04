"""
User SQLAlchemy ORM Model.

INTERN 2 TASK — Implement this model for user authentication.

Steps:
    1. Import Base, SQLAlchemy types, Mapped, mapped_column.
    2. Define the User class with the required fields.
    3. Never store plain passwords — only password_hash.
    4. Use the String type for the role field with a default of "user".

Required Fields:
    - user_id       : Integer, primary key, auto-increment
    - username      : String(80), unique, not nullable
    - email         : String(200), unique, not nullable
    - password_hash : String(255), not nullable
                      (Store the bcrypt hash from app.core.security.hash_password)
    - role          : String(20), not nullable, default="user"
                      (Allowed values defined in app.core.constants.UserRoles)
    - is_active     : Boolean, default=True
    - created_at    : DateTime, auto-set to UTC now

Security Notes:
    - NEVER store or log plain-text passwords.
    - The password hashing logic lives in app/core/security.py.
    - The route/service layer calls hash_password() BEFORE saving the user.

Reference: app/models/department.py
"""

# TODO: Import Base from app.database.base
# TODO: Import required SQLAlchemy types (Integer, String, Boolean, DateTime)
# TODO: Import Mapped, mapped_column from sqlalchemy.orm
# TODO: Import datetime, timezone from datetime module

# TODO: Define the User class inheriting from Base
# class User(Base):
#     __tablename__ = "users"
#
#     TODO: Add user_id (Integer, primary_key=True, autoincrement=True)
#
#     TODO: Add username (String(80), unique=True, nullable=False)
#
#     TODO: Add email (String(200), unique=True, nullable=False)
#
#     TODO: Add password_hash (String(255), nullable=False)
#           NEVER store plain passwords here!
#
#     TODO: Add role (String(20), nullable=False, default="user")
#           Valid values: "admin", "manager", "user"
#           See app.core.constants.UserRoles for the constants.
#
#     TODO: Add is_active (Boolean, nullable=False, default=True)
#
#     TODO: Add created_at (DateTime, default=lambda: datetime.now(timezone.utc))
#
#     TODO: Define __repr__ method
#           Example: f"<User id={self.user_id} username='{self.username}' role='{self.role}'>"
