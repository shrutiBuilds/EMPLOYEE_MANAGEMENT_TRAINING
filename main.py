"""
Application entry point.

Initializes the FastAPI application, registers all routers,
configures Swagger documentation, and registers global exception handlers.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api import department_routes
from app.core.config import settings
from app.core.exceptions import AppBaseException
from app.utils.logger import logger
from app.utils.response import error_response, success_response


# ------------------------------------------------------------------ #
#  Lifespan (startup / shutdown)
# ------------------------------------------------------------------ #

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Run startup and shutdown logic."""
    logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION} ...")
    yield
    logger.info(f"Shutting down {settings.APP_NAME}.")


# ------------------------------------------------------------------ #
#  FastAPI Application
# ------------------------------------------------------------------ #

app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)


# ------------------------------------------------------------------ #
#  CORS Middleware
# ------------------------------------------------------------------ #

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    # Tighten this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ------------------------------------------------------------------ #
#  Global Exception Handlers
# ------------------------------------------------------------------ #

@app.exception_handler(AppBaseException)
async def app_exception_handler(request: Request, exc: AppBaseException):
    """Convert all custom AppBaseExceptions into standardised JSON responses."""
    return error_response(
        message=exc.detail,
        status_code=exc.status_code,
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    """Catch-all handler for unexpected errors."""
    logger.exception(f"Unhandled exception on {request.method} {request.url}: {exc}")
    return error_response(
        message="An unexpected internal error occurred.",
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )


# ------------------------------------------------------------------ #
#  Router Registration
# ------------------------------------------------------------------ #

API_PREFIX = settings.API_V1_PREFIX

# ── COMPLETE REFERENCE MODULE ────────────────────────────────────────
app.include_router(department_routes.router, prefix=API_PREFIX)

# ── INTERN MODULES (uncomment when implemented) ──────────────────────
#
# from app.api import employee_routes
# app.include_router(employee_routes.router, prefix=API_PREFIX)
#
# from app.api import user_routes
# app.include_router(user_routes.router, prefix=API_PREFIX)
#
# from app.api import project_routes
# app.include_router(project_routes.router, prefix=API_PREFIX)
#
# from app.api import designation_routes
# app.include_router(designation_routes.router, prefix=API_PREFIX)


# ------------------------------------------------------------------ #
#  Health Check
# ------------------------------------------------------------------ #

@app.get(
    "/health",
    tags=["Health"],
    summary="Health check",
    response_description="Application health status.",
)
def health_check():
    """
    Simple health check endpoint.
    Returns HTTP 200 when the application is running.
    Used by load balancers and monitoring tools.
    """
    return success_response(
        message="Service is healthy.",
        data={
            "app": settings.APP_NAME,
            "version": settings.APP_VERSION,
            "status": "ok",
        },
    )


@app.get("/", include_in_schema=False)
def root():
    """Redirect hint for root URL."""
    return {"message": f"Welcome to {settings.APP_NAME}. Visit /docs for API documentation."}
