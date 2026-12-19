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

The repository is being organized as a monorepo:

- `backend/` — API, domain modules, persistence, migrations, tests.
- `apps/mobile/` — Flutter child application.
- `apps/parent-web/` — parent web application.
- `apps/admin-web/` — administration application.
- `ai/` — provider gateway and AI orchestration.
- `curriculum/` — versioned learning objectives and content.
- `infrastructure/` — local development and deployment assets.
- `docs/` — product, architecture, security, testing, and operational documentation.

## Development status

See [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md) for verified progress and blockers. A repository commit is not evidence that the application builds or passes tests; those statuses are recorded only after execution in a suitable environment.

## Local development

Setup instructions will be added with the backend and application foundations. Never commit real credentials. Use the checked-in `.env.example` as a template only.
