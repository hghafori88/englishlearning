# Changelog

All notable changes to this project are recorded here.

## 0.1.0 — 2026-12-20

- Initialized the previously empty GitHub repository.
- Reconstructed the approved PRD baseline and documented initial architecture and technical decisions.
- Added a minimal FastAPI service with liveness and PostgreSQL readiness routes.
- Added initial backend tests, Dockerfile, Docker Compose, and GitHub Actions backend CI workflow.
- No test or build result is claimed until executed by CI or a suitable local environment.

## Bootstrap verification update — 2026-12-20

- GitHub Actions installed the backend and development dependencies successfully.
- Ruff passed.
- Four asynchronous API health/readiness tests passed.
- Replaced deprecated synchronous Starlette TestClient usage with HTTPX ASGI transport.
- Upgraded the workflow to current Node 24 compatible GitHub Actions releases; that workflow-only revision is pending its own run.
