"""Pytest configuration and shared fixtures for the BeautyMatch backend tests.

This module exposes fixtures used across the test suite:

* :func:`test_app` returns the FastAPI application instance under test.
* :func:`async_client` provides an ``httpx.AsyncClient`` bound to that app
  for issuing in-process HTTP requests.
* :func:`test_settings` produces a configuration object with safe overrides
  suitable for testing.
"""

from typing import AsyncGenerator

import pytest
import pytest_asyncio
from fastapi import FastAPI
from httpx import AsyncClient

from src.config import Settings
from src.main import app as fastapi_app


@pytest.fixture(scope="module")
def test_app() -> FastAPI:
    """Return the FastAPI application instance used by the tests.

    A module-scoped fixture is sufficient because the application is stateless
    between requests and reusing it avoids repeating expensive startup work.
    """

    return fastapi_app


@pytest_asyncio.fixture(scope="function")
async def async_client(test_app: FastAPI) -> AsyncGenerator[AsyncClient, None]:
    """Yield an ``AsyncClient`` bound to the in-process FastAPI app.

    The client is function-scoped so each test gets a clean transport and any
    per-request state cannot leak between tests.
    """

    async with AsyncClient(app=test_app, base_url="http://test") as client:
        yield client


@pytest.fixture(scope="session")
def test_settings() -> Settings:
    """Return a :class:`Settings` instance with test-safe overrides.

    External services are replaced with local placeholders so the suite never
    reaches real infrastructure. Reused across the session because the values
    are immutable for the duration of a test run.
    """

    return Settings(
        environment="test",
        debug=True,
        database_url="postgresql+asyncpg://test:test@localhost:5432/beautymatch_test",
        redis_url="redis://localhost:6379/1",
        aws_access_key_id="test-access-key",
        aws_secret_access_key="test-secret-key",
        s3_bucket_name="beautymatch-media-test",
        cdn_domain="https://cdn.test.local",
        jwt_secret_key="test-secret-key-for-tests-only-min-32-chars",
    )
</content>
</invoke>