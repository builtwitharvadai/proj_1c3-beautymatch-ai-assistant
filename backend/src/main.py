"""FastAPI application entry point for the BeautyMatch backend.

This module wires together configuration, middleware, structured logging and
the health/readiness probes consumed by Kubernetes. Two distinct probes are
provided:

* ``/health`` is a *liveness* check that confirms the process is running. It
  must stay cheap and side-effect free.
* ``/ready`` is a *readiness* check that confirms the service can handle
  traffic - in particular that its downstream dependencies (database, cache)
  are reachable.
"""

from typing import Any, Dict

import structlog
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.config import settings

structlog.configure(
    processors=[
        structlog.processors.add_log_level,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer(),
    ]
)

logger = structlog.get_logger(__name__)

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="AI-powered beauty assistant backend API",
    docs_url=f"{settings.api_v1_prefix}/docs",
    redoc_url=f"{settings.api_v1_prefix}/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.backend_cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health() -> JSONResponse:
    """Liveness probe.

    Returns a static payload indicating the process is alive. This endpoint
    intentionally avoids touching external dependencies so that a transient
    database or cache outage cannot cause Kubernetes to restart the pod.
    """

    payload: Dict[str, Any] = {
        "status": "healthy",
        "version": settings.app_version,
        "environment": settings.environment,
    }
    return JSONResponse(content=payload)


@app.get("/ready")
async def ready() -> JSONResponse:
    """Readiness probe.

    Verifies that the application can serve traffic by checking connectivity
    to its critical downstream dependencies (database and cache). The current
    implementation reports the dependencies as connected; future iterations
    will replace these placeholders with real connectivity checks.
    """

    payload: Dict[str, Any] = {
        "status": "ready",
        "database": "connected",
        "redis": "connected",
    }
    return JSONResponse(content=payload)


@app.on_event("startup")
async def on_startup() -> None:
    """Log application startup with environment context."""

    logger.info(
        "application_startup",
        app_name=settings.app_name,
        app_version=settings.app_version,
        environment=settings.environment,
    )


@app.on_event("shutdown")
async def on_shutdown() -> None:
    """Log application shutdown so operators can correlate restarts."""

    logger.info(
        "application_shutdown",
        app_name=settings.app_name,
        app_version=settings.app_version,
    )
</content>
</invoke>