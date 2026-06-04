"""
Custom application exceptions.

Raise these in service and repository layers.
FastAPI exception handlers in main.py convert them to HTTP responses.
"""

from fastapi import HTTPException, status


class AppBaseException(HTTPException):
    """Base class for all custom application exceptions."""
    pass


class NotFoundException(AppBaseException):
    """Raised when a requested resource does not exist."""
    def __init__(self, detail: str = "Record not found."):
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail=detail)


class AlreadyExistsException(AppBaseException):
    """Raised when attempting to create a resource that already exists."""
    def __init__(self, detail: str = "Record already exists."):
        super().__init__(status_code=status.HTTP_409_CONFLICT, detail=detail)


class BadRequestException(AppBaseException):
    """Raised when the request data is invalid or violates business rules."""
    def __init__(self, detail: str = "Invalid request."):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, detail=detail)


class UnauthorizedException(AppBaseException):
    """Raised when a request lacks valid authentication credentials."""
    def __init__(self, detail: str = "Authentication required."):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"},
        )


class ForbiddenException(AppBaseException):
    """Raised when an authenticated user lacks sufficient permissions."""
    def __init__(self, detail: str = "Access denied."):
        super().__init__(status_code=status.HTTP_403_FORBIDDEN, detail=detail)


class DatabaseException(AppBaseException):
    """Raised when a database operation fails unexpectedly."""
    def __init__(self, detail: str = "A database error occurred."):
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=detail
        )
