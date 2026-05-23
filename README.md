# proj_1c3-beautymatch-ai-assistant

A comprehensive beauty assistant mobile application that leverages AI to analyze facial features and skin tone, providing personalized makeup tutorials, skincare recommendations, and product suggestions. The app allows users to upload images or videos for step-by-step makeup guidance tailored to their unique face shape and skin characteristics, wit

## Project Overview

BeautyMatch AI Assistant is an AI-powered beauty platform that analyzes facial features (face shape, skin tone, landmarks) to deliver personalized makeup tutorials, skincare guidance, and product recommendations. The backend exposes a FastAPI service that powers the mobile client with ML inference, recommendation engines, and media management.

## Prerequisites

- Python 3.11+
- Poetry 1.7+
- Docker 24.0+

## Local Development Setup

```bash
cd backend
poetry install
poetry shell
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

Copy the example environment file and adjust values for your local environment:

```bash
cp backend/.env.example backend/.env
```

## Docker Usage

Build the backend image:

```bash
docker build -t beautymatch-backend:latest ./backend
```

Run the container:

```bash
docker run --rm -p 8000:8000 --env-file backend/.env beautymatch-backend:latest
```

Run with Docker Compose (when the compose file is available):

```bash
docker-compose up --build
```

## Code Quality

Format with `black`:

```bash
poetry run black src tests
```

Lint with `flake8`:

```bash
poetry run flake8 src tests
```

Lint with `pylint`:

```bash
poetry run pylint src
```

Type-check with `mypy`:

```bash
poetry run mypy src
```

## Testing

Run the test suite with coverage:

```bash
poetry run pytest
```

The default configuration enforces 90% coverage across `src/` and produces an HTML report under `htmlcov/`.

## Pre-commit Hooks

Install and activate the pre-commit hooks (run once per clone):

```bash
poetry run pre-commit install
```

Run all hooks against the current tree:

```bash
poetry run pre-commit run --all-files
```

## Project Structure

```
.
├── backend/
│   ├── src/
│   │   ├── __init__.py
│   │   ├── config.py        # Pydantic settings loaded from environment
│   │   └── main.py          # FastAPI application entry point
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── conftest.py      # Shared pytest fixtures
│   │   ├── test_main.py     # Health and readiness endpoint tests
│   │   └── test_config.py   # Configuration validation tests
│   ├── Dockerfile           # Multi-stage container build
│   ├── pyproject.toml       # Poetry project definition and tool config
│   ├── .env.example         # Documented environment variable template
│   ├── .pre-commit-config.yaml
│   └── .dockerignore
├── .gitignore
└── README.md
```

## API Documentation

Once the application is running, interactive API documentation is available at:

- Swagger UI: `http://localhost:8000/api/v1/docs`
- ReDoc: `http://localhost:8000/api/v1/redoc`

Health and readiness probes are exposed at `http://localhost:8000/health` and `http://localhost:8000/ready`.

## Contributing Guidelines

- **Branch naming:** use `feature/<short-description>`, `fix/<short-description>`, or `chore/<short-description>`.
- **Commit messages:** follow Conventional Commits, e.g. `feat: add face shape classifier` or `fix: correct CORS origin parsing`.
- **Pull request process:** open a PR against `main`, ensure CI is green (lint, type check, tests, coverage gate), request at least one reviewer, and squash-merge once approved.

## Environment Variables

All configuration is driven by environment variables loaded via Pydantic Settings. See `backend/.env.example` for the complete list of required and optional variables along with documentation for each.
</content>
</invoke>