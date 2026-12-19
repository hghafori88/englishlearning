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
- Flutter native runner directories are generated via `flutter create` by scripts/CI to keep generated platform boilerplate out of the source increment.
- Parent/admin web applications are responsive RTL-first static ES modules with browser-native modules and no runtime UI framework in the initial increment.
- GitHub Actions is the backend and mobile verification environment.
- Secrets are supplied only via environment/secret stores, never committed.

## ADR-010 — Parent phone identity storage

**Status:** ACCEPTED AS DATA MODEL; CRYPTO IMPLEMENTATION PARTIAL.

The Parent record stores a unique `phone_lookup_hash` and a `phone_ciphertext`, not a plaintext phone number. The intended implementation uses a keyed digest for exact lookup and Fernet authenticated encryption for storage. Secrets are environment-configured. Managed KMS/secret storage, rotation, incident recovery and operational key controls are not implemented; do not enable real parent accounts until those controls are in place.

## ADR-011 — Consent is bound to the owning parent-child pair

**Status:** ACCEPTED AND SCHEMA-IMPLEMENTED.

Consent rows include both child_id and parent_id and reference a unique (id, parent_id) pair on the child record. This prevents a different parent from registering consent against that child at the relational layer. Application APIs and negative ownership tests are implemented.

## ADR-012 — Learning mastery requires independent evidence

**Status:** IMPLEMENTED AS INITIAL PILOT RULE.

The first mastery gate requires at least three server-evaluated repeated-success events, one delayed-recall pass, and one transfer pass. Completion, points, and one correct answer are not enough. These thresholds are engineering defaults for pilot evaluation, not a validated psychometric measure.

## ADR-013 — AI providers fail closed when unavailable

**Status:** IMPLEMENTED.

The AI Gateway exposes provider protocols and a missing-provider implementation that raises an availability error. It does not generate synthetic production content when credentials or a provider are absent. Persistent budgets and safety moderation remain pending.

## ADR-014 — Admin identity is separate from parent identity

**Status:** IMPLEMENTED IN INITIAL FORM; SECURITY HARDENING PENDING.

Admin accounts are provisioned by a one-time operator bootstrap script. Passwords are hashed with Argon2id. Admin sessions are random opaque tokens whose HMAC digests are stored in the database, and content-management APIs enforce admin roles. MFA, edge login throttling, password recovery, audit alerts and a managed key store remain required before production.
