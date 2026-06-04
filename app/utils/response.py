"""
Standardised API response utilities.

Every endpoint must return a response built with one of these helpers
so clients receive a consistent envelope format:

    {
        "success": true | false,
        "message": "Human-readable message",
        "data":    <payload or null>,
        "errors":  <error details or null>
    }
"""

from typing import Any, Optional
from fastapi.responses import JSONResponse


def success_response(
    message: str,
    data: Any = None,
    status_code: int = 200,
) -> JSONResponse:
    """
    Build a successful API response.

    Args:
        message:     Human-readable success message.
        data:        The response payload (list, dict, or scalar).
        status_code: HTTP status code (default 200).

    Returns:
        JSONResponse with the standard envelope.
    """
    return JSONResponse(
        status_code=status_code,
        content={
            "success": True,
            "message": message,
            "data": data,
            "errors": None,
        },
    )


def error_response(
    message: str,
    errors: Any = None,
    status_code: int = 400,
) -> JSONResponse:
    """
    Build a failure API response.

    Args:
        message:     Human-readable error message.
        errors:      Detailed error info (validation errors, stack trace, etc.).
        status_code: HTTP status code (default 400).

    Returns:
        JSONResponse with the standard envelope.
    """
    return JSONResponse(
        status_code=status_code,
        content={
            "success": False,
            "message": message,
            "data": None,
            "errors": errors,
        },
    )


def paginated_response(
    message: str,
    data: list,
    total: int,
    page: int,
    limit: int,
    status_code: int = 200,
) -> JSONResponse:
    """
    Build a paginated success response.

    Args:
        message:     Human-readable message.
        data:        The page of results.
        total:       Total number of records across all pages.
        page:        Current page number (1-based).
        limit:       Page size.
        status_code: HTTP status code (default 200).

    Returns:
        JSONResponse with pagination metadata embedded in the envelope.
    """
    total_pages = (total + limit - 1) // limit if limit > 0 else 0
    return JSONResponse(
        status_code=status_code,
        content={
            "success": True,
            "message": message,
            "data": data,
            "errors": None,
            "pagination": {
                "total": total,
                "page": page,
                "limit": limit,
                "total_pages": total_pages,
                "has_next": page < total_pages,
                "has_prev": page > 1,
            },
        },
    )
