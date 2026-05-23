"""Application configuration module.

Defines a strongly-typed :class:`Settings` model that loads its values from
environment variables (and an optional ``.env`` file) using
``pydantic-settings``. Validation runs at import time so misconfiguration is
surfaced before the application starts serving traffic.
"""

from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Type-safe container for all runtime configuration.

    Each field is documented with its purpose. Required fields (those declared
    with ``...``) must be provided via environment variables or the ``.env``
    file - otherwise application startup fails with a clear validation error.
    """

    app_name: str = Field(
        default="BeautyMatch Backend",
        description="Human readable application name used in logs and API metadata.",
    )
    app_version: str = Field(
        default="0.1.0",
        description="Semantic version of the running application.",
    )
    environment: str = Field(
        default="development",
        description="Deployment environment: development, staging, or production.",
    )
    debug: bool = Field(
        default=True,
        description="Enables verbose debug behaviour. Must be disabled in production.",
    )
    log_level: str = Field(
        default="INFO",
        description="Root log level: DEBUG, INFO, WARNING, ERROR, or CRITICAL.",
    )
    api_v1_prefix: str = Field(
        default="/api/v1",
        description="URL prefix mounted by the versioned API router.",
    )
    backend_cors_origins: List[str] = Field(
        default=["http://localhost:3000"],
        description="Origins allowed by the CORS middleware.",
    )
    database_url: str = Field(
        ...,
        description="PostgreSQL connection string (async driver, e.g. postgresql+asyncpg://...).",
    )
    redis_url: str = Field(
        ...,
        description="Redis connection string used for caching and task coordination.",
    )
    aws_access_key_id: str = Field(
        ...,
        description="AWS access key id used to authenticate against S3.",
    )
    aws_secret_access_key: str = Field(
        ...,
        description="AWS secret access key used to authenticate against S3.",
    )
    aws_region: str = Field(
        default="us-east-1",
        description="AWS region hosting the S3 bucket and related services.",
    )
    s3_bucket_name: str = Field(
        ...,
        description="Name of the S3 bucket used to store uploaded media and ML artifacts.",
    )
    cdn_domain: str = Field(
        ...,
        description="Public CDN domain that fronts the S3 bucket for media delivery.",
    )
    jwt_secret_key: str = Field(
        ...,
        min_length=32,
        description="Secret used to sign JWT tokens. Must be at least 32 characters.",
    )
    jwt_algorithm: str = Field(
        default="HS256",
        description="Algorithm used to sign and verify JWT tokens.",
    )
    jwt_access_token_expire_minutes: int = Field(
        default=30,
        description="Lifetime of issued access tokens in minutes.",
    )
    jwt_refresh_token_expire_days: int = Field(
        default=7,
        description="Lifetime of issued refresh tokens in days.",
    )
    ml_model_path: str = Field(
        default="/models",
        description="Filesystem path where ML model artifacts are mounted.",
    )
    ml_model_version: str = Field(
        default="v1",
        description="Active ML model version tag.",
    )
    prometheus_port: int = Field(
        default=9090,
        description="Port exposed by the Prometheus metrics endpoint.",
    )

    class Config:
        """Pydantic settings configuration."""

        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


settings = Settings()
</content>
</invoke>