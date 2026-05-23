"""Unit tests for :mod:`src.config`.

The suite verifies default values, environment variable loading, validation of
required fields and constraint enforcement on the JWT secret and CORS origins.
"""

from typing import Any

import pytest
from pydantic import ValidationError

from src.config import Settings


def _required_env() -> dict[str, Any]:
    """Return the minimal set of required values for a valid :class:`Settings`."""

    return {
        "database_url": "postgresql+asyncpg://user:pass@localhost:5432/db",
        "redis_url": "redis://localhost:6379/0",
        "aws_access_key_id": "test-access-key",
        "aws_secret_access_key": "test-secret-key",
        "s3_bucket_name": "beautymatch-media-test",
        "cdn_domain": "https://cdn.test.local",
        "jwt_secret_key": "this-is-a-very-long-test-secret-key!",
    }


def test_settings_defaults() -> None:
    """Settings populated with only required fields exposes documented defaults."""

    settings = Settings(**_required_env())

    assert settings.app_name == "BeautyMatch Backend"
    assert settings.app_version == "0.1.0"
    assert settings.environment == "development"
    assert settings.debug is True
    assert settings.log_level == "INFO"


def test_settings_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Settings loads values from process environment variables."""

    env = {
        "APP_NAME": "BeautyMatch Custom",
        "APP_VERSION": "9.9.9",
        "ENVIRONMENT": "staging",
        "DEBUG": "false",
        "LOG_LEVEL": "WARNING",
        "DATABASE_URL": "postgresql+asyncpg://env:env@db:5432/env_db",
        "REDIS_URL": "redis://env-redis:6379/2",
        "AWS_ACCESS_KEY_ID": "env-access-key",
        "AWS_SECRET_ACCESS_KEY": "env-secret-key",
        "S3_BUCKET_NAME": "env-bucket",
        "CDN_DOMAIN": "https://cdn.env.local",
        "JWT_SECRET_KEY": "env-jwt-secret-that-is-long-enough-1234",
    }
    for key, value in env.items():
        monkeypatch.setenv(key, value)

    settings = Settings()

    assert settings.app_name == "BeautyMatch Custom"
    assert settings.app_version == "9.9.9"
    assert settings.environment == "staging"
    assert settings.debug is False
    assert settings.log_level == "WARNING"
    assert settings.database_url == env["DATABASE_URL"]
    assert settings.redis_url == env["REDIS_URL"]
    assert settings.s3_bucket_name == "env-bucket"


def test_settings_validation_required_fields(monkeypatch: pytest.MonkeyPatch) -> None:
    """Missing required fields raise a :class:`ValidationError`."""

    for key in (
        "DATABASE_URL",
        "REDIS_URL",
        "AWS_ACCESS_KEY_ID",
        "AWS_SECRET_ACCESS_KEY",
        "S3_BUCKET_NAME",
        "CDN_DOMAIN",
        "JWT_SECRET_KEY",
    ):
        monkeypatch.delenv(key, raising=False)

    with pytest.raises(ValidationError) as exc_info:
        Settings(_env_file=None)

    error_fields = {error["loc"][0] for error in exc_info.value.errors()}
    assert "database_url" in error_fields
    assert "redis_url" in error_fields
    assert "jwt_secret_key" in error_fields


def test_jwt_secret_key_min_length() -> None:
    """A JWT secret shorter than 32 characters is rejected."""

    overrides = _required_env()
    overrides["jwt_secret_key"] = "too-short"

    with pytest.raises(ValidationError) as exc_info:
        Settings(**overrides)

    assert any(error["loc"][0] == "jwt_secret_key" for error in exc_info.value.errors())


def test_cors_origins_parsing() -> None:
    """``backend_cors_origins`` is exposed as a list of strings."""

    overrides = _required_env()
    overrides["backend_cors_origins"] = [
        "http://localhost:3000",
        "http://localhost:8080",
    ]

    settings = Settings(**overrides)

    assert isinstance(settings.backend_cors_origins, list)
    assert "http://localhost:3000" in settings.backend_cors_origins
    assert "http://localhost:8080" in settings.backend_cors_origins
</content>
</invoke>