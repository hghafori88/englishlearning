# Technical Decisions and ADR Index

## Accepted product and architecture decisions

| ID | Decision | Status | Rationale |
|---|---|---|---|
| ADR-001 | Modular monolith for initial release | ACCEPTED | Low operational overhead with clear domain boundaries |
| ADR-002 | Flutter for child mobile application | ACCEPTED | One codebase for Android and iOS |
| ADR-003 | Responsive web for parent and administration | ACCEPTED | Avoids separate native parent apps in MVP |
| ADR-004 | FastAPI/Python backend with PostgreSQL | ACCEPTED | Fits API, data, and AI integration requirements |
| ADR-005 | Provider-independent AI Gateway | ACCEPTED | Limits vendor lock-in |
| ADR-006 | Expert-defined curriculum with bounded AI adaptation | ACCEPTED | Keeps educational content controlled |
| ADR-007 | Child MVP age range is 6–8; future audience 3–12 | ACCEPTED | Focused initial UX and progression |
| ADR-008 | Parent interface is Persian RTL; learning content is English | ACCEPTED | Matches initial audience |
| ADR-009 | Child sessions target 5–10 minutes and adapt to engagement | ACCEPTED | Short, age-appropriate interaction |

## Engineering defaults selected for implementation

- Python 3.12+.
- SQLAlchemy 2.x asynchronous database access; Alembic migrations to be added.
- React + TypeScript + Vite is the proposed web baseline; validate against hosting and dependency constraints during web foundation work.
- REST API prefix: `/api/v1`.
- UTC timestamps in storage; localized Persian calendar formatting in presentation only.
- Automated checks through GitHub Actions.
- Secrets are supplied only via environment/secret stores, never committed.

## Open decisions (not blockers for foundational work)

- SMS/OTP provider and delivery-region constraints.
- Concrete ASR, TTS, LLM, and pronunciation assessment providers.
- Object storage provider for audio/content assets.
- Production hosting, monitoring, and backup service.
- Analytics and crash-reporting providers, subject to privacy review.
