"""
User Pydantic Schemas.

INTERN 2 TASK — Create schemas for user registration, login, and responses.

Required Schemas:

1. UserRegister  — used in POST /auth/register body
   Fields:
     - username  : str, required, 3–80 chars
     - email     : EmailStr, required
     - password  : str, required, min 8 chars (plain-text; hashed in service)
     - role      : Optional[str], default="user"
                   (Allowed: "admin", "manager", "user" from UserRoles constants)

2. UserLogin  — used in POST /auth/login body
   Fields:
     - username : str, required
     - password : str, required (plain-text; compared against hash in service)

3. TokenResponse  — returned after a successful login
   Fields:
     - access_token : str
     - token_type   : str (always "bearer")
     - expires_in   : int (seconds until expiry)

4. UserOut  — used in read endpoints (profile, user list)
   Fields: user_id, username, email, role, is_active, created_at
   MUST NOT include password_hash.

TODO List:
    [ ] Import BaseModel, Field, field_validator, EmailStr from pydantic
    [ ] Import Optional from typing
    [ ] Import UserRoles from app.core.constants
    [ ] Define UserRegister schema
    [ ] Add password validator: min 8 chars, must contain at least one digit
    [ ] Add role validator: must be one of UserRoles.ALL
    [ ] Define UserLogin schema
    [ ] Define TokenResponse schema
    [ ] Define UserOut schema with from_attributes = True

Security Reminder:
    - NEVER include password or password_hash in UserOut or TokenResponse.
    - The hashing is done in user_service.py using app.core.security.hash_password().

Reference: app/schemas/department_schema.py
"""

# TODO: from pydantic import BaseModel, Field, field_validator, EmailStr
# TODO: from typing import Optional
# TODO: from datetime import datetime
# TODO: from app.core.constants import UserRoles


# ── UserRegister ────────────────────────────────────────────────────

# TODO: class UserRegister(BaseModel):
#     TODO: username field (str, min_length=3, max_length=80)
#
#     TODO: email field (EmailStr — Pydantic validates format automatically)
#
#     TODO: password field (str, min_length=8)
#           This is the PLAIN TEXT password from the request.
#           The service layer will hash it before saving.
#
#     TODO: role field (Optional[str], default="user")
#
#     TODO: @field_validator("password")
#           Validate at least one digit is present.
#           Raise ValueError if not.
#
#     TODO: @field_validator("role")
#           Validate role is in UserRoles.ALL list.
#           Raise ValueError with descriptive message if not.


# ── UserLogin ───────────────────────────────────────────────────────

# TODO: class UserLogin(BaseModel):
#     TODO: username field (str)
#     TODO: password field (str) — plain text, verified against hash in service


# ── TokenResponse ───────────────────────────────────────────────────

# TODO: class TokenResponse(BaseModel):
#     TODO: access_token field (str) — the JWT string
#     TODO: token_type field (str, default="bearer")
#     TODO: expires_in field (int) — seconds until the token expires


# ── UserOut ─────────────────────────────────────────────────────────

# TODO: class UserOut(BaseModel):
#     TODO: user_id field (int)
#     TODO: username field (str)
#     TODO: email field (str)
#     TODO: role field (str)
#     TODO: is_active field (bool)
#     TODO: created_at field (datetime)
#
#     TODO: model_config = {"from_attributes": True}
#     NOTE: Do NOT include password or password_hash here!
