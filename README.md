# English Learning Platform

AI-assisted adaptive English learning for Persian-speaking children aged 6–8 (initial release), with a Flutter child application, responsive Persian parent web application, FastAPI backend, PostgreSQL, and a provider-independent AI gateway.

## Current repository status

This repository was initialized from an empty GitHub repository on 2026-12-20. The approved product decisions and requirements available to the engineering workspace are being reconstructed into versioned product and engineering documentation. No pre-existing source code or assets were present to preserve.

## Product baseline

- Child application: Flutter for Android and iOS.
- Parent and administration experiences: responsive web applications; parent-facing UI is Persian and RTL.
- Backend: Python 3.12+ / FastAPI, PostgreSQL, versioned REST API.
- AI: provider-independent interfaces for ASR, TTS, LLM, and pronunciation assessment.
- Architecture: modular monolith for the initial release.
- Learning model: expert-defined curriculum and learning objectives with adaptive sequencing and practice.
- Privacy: parent-controlled child profiles, data minimization, explicit consent, and retention/deletion controls.

## Repository layout

- `backend/` — API, domain modules, persistence, and tests.
- `apps/mobile/` — planned Flutter child application.
- `apps/parent-web/` — planned parent web application.
- `apps/admin-web/` — planned administration application.
- `ai/` — planned provider gateway and AI orchestration.
- `curriculum/` — planned versioned learning objectives and content.
- `infrastructure/` — deployment and operations assets.
- `docs/` — product, architecture, security, testing, and operational documentation.

## Current implementation boundary

The current codebase contains only a minimal FastAPI bootstrap: root metadata, liveness, PostgreSQL readiness, configuration, and two initial tests. Authentication, child profiles, curriculum APIs, learning engine, AI providers, Flutter, and web apps have not yet been implemented. Follow [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md) and [docs/KNOWN_LIMITATIONS.md](docs/KNOWN_LIMITATIONS.md).

## Local backend development

Requirements: Python 3.12 or newer. PostgreSQL is optional for the liveness tests and required for the readiness endpoint.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
python -m pip install --upgrade pip
pip install -e ".[dev]"
ruff check backend
pytest
```

If PowerShell blocks activation, use the Python executable directly: `.\.venv\Scripts\python.exe -m pytest`.

### macOS / Linux

```bash
python3.12 -m venv .venv
source .venv/bin/activate
cp .env.example .env
python -m pip install --upgrade pip
pip install -e ".[dev]"
ruff check backend
pytest
```

### Run API and PostgreSQL with Docker Compose

```bash
docker compose up --build
```

On Windows PowerShell, the same command is `docker compose up --build`. The API listens at `http://localhost:8000`; liveness is available at `/api/v1/health/live`, and readiness at `/api/v1/health/ready`.

The Compose password is explicitly development-only. Do not reuse it outside a local environment or expose the Compose database port to an untrusted network.

## Git workflow

Bootstrap work is being developed on `work/bootstrap-foundation`; `main` is kept as the initialized baseline. Changes should be reviewed and merged by pull request after CI and code review.
