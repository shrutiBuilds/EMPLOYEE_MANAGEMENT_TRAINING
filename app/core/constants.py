"""
Application-wide constants.
"""


class ResponseMessages:
    """Standard API response messages."""

    # Generic
    SUCCESS = "Operation completed successfully."
    CREATED = "Record created successfully."
    UPDATED = "Record updated successfully."
    DELETED = "Record deleted successfully."
    NOT_FOUND = "Record not found."
    BAD_REQUEST = "Invalid request data."
    UNAUTHORIZED = "Authentication credentials are missing or invalid."
    FORBIDDEN = "You do not have permission to perform this action."
    INTERNAL_ERROR = "An unexpected error occurred. Please try again later."
    CONFLICT = "A record with the same data already exists."

    # Department-specific
    DEPARTMENT_NOT_FOUND = "Department not found."
    DEPARTMENT_NAME_EXISTS = "A department with this name already exists."
    DEPARTMENT_CREATED = "Department created successfully."
    DEPARTMENT_UPDATED = "Department updated successfully."
    DEPARTMENT_DELETED = "Department deactivated successfully."

    # Employee-specific (placeholder for Intern 1)
    EMPLOYEE_NOT_FOUND = "Employee not found."
    EMPLOYEE_EMAIL_EXISTS = "An employee with this email already exists."

    # User-specific (placeholder for Intern 2)
    USER_NOT_FOUND = "User not found."
    USERNAME_EXISTS = "This username is already taken."
    INVALID_CREDENTIALS = "Invalid username or password."

    # Project-specific (placeholder for Intern 3)
    PROJECT_NOT_FOUND = "Project not found."

    # Designation-specific (placeholder for Intern 4)
    DESIGNATION_NOT_FOUND = "Designation not found."


class UserRoles:
    """Allowed user roles."""
    ADMIN = "admin"
    MANAGER = "manager"
    USER = "user"

    ALL = [ADMIN, MANAGER, USER]


class ProjectStatus:
    """Allowed project status values."""
    PENDING = "pending"
    ACTIVE = "active"
    ON_HOLD = "on_hold"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

    ALL = [PENDING, ACTIVE, ON_HOLD, COMPLETED, CANCELLED]


class Pagination:
    DEFAULT_PAGE = 1
    DEFAULT_LIMIT = 10
    MAX_LIMIT = 100
