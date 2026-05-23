"""Unit tests for the main FastAPI application.

These tests focus on the public probe endpoints (``/health`` and ``/ready``)
and on the CORS middleware wiring. They are designed to drive coverage of
``src/main.py`` above the 90% threshold enforced by ``pytest-cov``.
"""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_health_endpoint(async_client: AsyncClient) -> None:
    """The liveness probe returns 200 and an envelope describing the service."""

    response = await async_client.get("/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "healthy"
    assert "version" in body
    assert "environment" in body


@pytest.mark.asyncio
async def test_ready_endpoint(async_client: AsyncClient) -> None:
    """The readiness probe reports the status of downstream dependencies."""

    response = await async_client.get("/ready")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ready"
    assert "database" in body
    assert "redis" in body


@pytest.mark.asyncio
async def test_health_endpoint_structure(async_client: AsyncClient) -> None:
    """The health response contains exactly the documented keys."""

    response = await async_client.get("/health")

    assert response.status_code == 200
    body = response.json()
    assert set(body.keys()) == {"status", "version", "environment"}
    assert isinstance(body["status"], str)
    assert isinstance(body["version"], str)
    assert isinstance(body["environment"], str)


@pytest.mark.asyncio
async def test_cors_headers(async_client: AsyncClient) -> None:
    """CORS middleware echoes allowed origins on cross-origin requests."""

    response = await async_client.get(
        "/health",
        headers={"Origin": "http://localhost:3000"},
    )

    assert response.status_code == 200
    assert "access-control-allow-origin" in {k.lower() for k in response.headers.keys()}
</content>
</invoke>