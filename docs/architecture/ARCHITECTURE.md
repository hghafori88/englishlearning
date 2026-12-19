# System Architecture — Initial Baseline

## 1. Architectural style

Use a modular monolith for the MVP. Deploy the API as one service while keeping domain responsibilities separated in code. Do not split into microservices until measurable scaling or team-ownership needs justify the operational cost.

## 2. Logical components

- **Parent/Admin Web:** responsive React/TypeScript clients; parent-facing interface in Persian RTL.
- **Child Mobile:** Flutter application for Android and iOS.
- **API:** FastAPI REST API under `/api/v1`.
- **Identity & Access:** parent OTP authentication, sessions, role authorization, and child ownership checks.
- **Child & Family:** parent accounts, child profiles, consent, and family settings.
- **Curriculum:** reviewed objectives, lessons, activities, stories, and versioning.
- **Learning Engine:** event-based evidence, skill progress, adaptive sequencing, spaced review.
- **AI Gateway:** provider contracts, safety boundaries, budgets, routing, retries, and usage logs.
- **Reporting:** parent-readable summaries derived from learning evidence.
- **Persistence:** PostgreSQL; object storage for audio/content only when justified and consented.

## 3. Trust boundaries

1. Public clients are untrusted; all authorization decisions occur on the backend.
2. Child identity is selected through an authenticated parent session; clients cannot assert ownership.
3. Administrative APIs require separate role checks and must not rely on hidden UI controls.
4. AI providers are external processors. Send only the minimum context and avoid direct identifiers.
5. Uploaded audio is untrusted input and must be size/type limited, short-lived, and purpose-limited.

## 4. API conventions

- Prefix: `/api/v1`.
- JSON request/response payloads with Pydantic validation.
- UTC timestamps in API/storage; Persian calendar formatting is a presentation concern.
- Stable error envelope and request correlation IDs to be defined before domain API expansion.
- OpenAPI docs disabled in production unless separately protected and explicitly enabled.

## 5. Persistence boundaries

PostgreSQL is the source of truth for identity, child profiles, consent, curriculum assignments, learning evidence, review schedules, and audit events. Store append-only learning/assessment evidence where auditability is important; derive progress views from evidence rather than overwriting history.

## 6. AI boundaries

The application calls an internal AI Gateway. Domain services must not call vendor SDKs directly. Each provider adapter implements a contract and reports usage metadata. Non-AI lessons must continue to work if the AI Gateway or a provider is unavailable.

## 7. Initial runtime foundation

The first code increment provides FastAPI, liveness and readiness endpoints, environment-driven settings, Dockerfile, Docker Compose, and GitHub Actions backend checks. This foundation is not yet a complete production system.
