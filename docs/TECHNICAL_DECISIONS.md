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

## Engineering decisions

- Python 3.12+.
- SQLAlchemy 2.x asynchronous DB engine and Alembic migrations.
- PostgreSQL 16 in CI; local Compose definition uses PostgreSQL 16.
- REST API prefix: `/api/v1`.
- UTC timestamps in storage; localized Persian calendar formatting in presentation only.
- React + TypeScript + Vite remains the proposed web baseline, to be fixed when web implementation begins.
- GitHub Actions is the backend verification environment at this stage.
- Secrets are supplied only via environment/secret stores, never committed.

## ADR-010 — Parent phone identity storage

**Status:** ACCEPTED AS DATA MODEL; CRYPTO IMPLEMENTATION PENDING.

The Parent record stores a unique `phone_lookup_hash` and a `phone_ciphertext`, not a plaintext phone number. The intended implementation is a keyed digest for exact lookup and authenticated encryption for recovery/communications where required. Keys must be managed outside the database using a secret manager or KMS-backed strategy, with rotation and environment separation. No cryptographic helper, key lifecycle, or OTP service is implemented yet; do not create real parent records until those controls exist.

## ADR-011 — Consent is bound to the owning parent-child pair

**Status:** ACCEPTED AND SCHEMA-IMPLEMENTED.

Consent rows include both child_id and parent_id and reference a unique (id, parent_id) pair on the child record. This prevents a different parent from registering consent against that child at the relational layer. Application authorization and consent APIs are still required.

## Open decisions (not blockers for foundational work)

- SMS/OTP provider and delivery-region constraints.
- Concrete ASR, TTS, LLM, and pronunciation assessment providers.
- Object storage provider for audio/content assets.
- Production hosting, monitoring, and backup service.
- Analytics and crash-reporting providers, subject to privacy review.
