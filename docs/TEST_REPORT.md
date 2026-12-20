# Test Report

**Reporting date:** 2026-12-20

## Verified backend baseline (through migration 0003)

- Workflow: [Backend CI run 50555307091](https://github.com/hghafori88/englishlearning/actions/runs/50555307091)
- Commit tested: `1d7b2fb8a0a78e88f1fd19b97db3dac5edc4f631`
- Environment: GitHub-hosted Ubuntu runner, Python 3.12.16, PostgreSQL 16 service, pytest 8.4.2.
- PostgreSQL service startup: PASS.
- Alembic `upgrade head` and `current` through revision 0003: PASS.
- Ruff: PASS.
- Pytest: 31 passed in 1.29 seconds.
- Overall workflow: SUCCESS.

This result does not verify later admin models, migration 0004, admin APIs, or the updated Docker/seed workflow.

## Backend coverage in the verified baseline

| Test group | Coverage | Result |
|---|---|---|
| AI Gateway | Provider call, usage hook, missing-provider failure, timeout, empty LLM request | PASS |
| Parent auth | OTP crypto and service, token hashing, request throttling, logout/revocation | PASS |
| Child API | Authenticated child profile flows, consent history, no cross-parent access | PASS |
| Learning engine | Evidence distinctions, mastery gate, review intervals, failed response reset, owner scope | PASS |
| Database models | Parent/child/consent/OTP/session constraints | PASS |
| Health API | Liveness/root and readiness success/failure | PASS |

## Client verification

| Component | Check | Result | Notes |
|---|---|---|---|
| Parent web | Node built-in API client tests | PASS | Five tests |
| Parent web | JavaScript syntax check | PASS | `node --check` |
| Flutter mobile | Static analysis | PASS | CI runner, after migration to standalone Material package |
| Flutter mobile | Widget test | PASS | CI runner; compact-screen scroll regression fixed |
| Flutter Android | Release APK build | NOT VERIFIED | Awaiting final workflow completion |
| Flutter iOS | No-code-sign build | NOT VERIFIED | macOS workflow added; awaiting final result |
| Admin web | Node tests/syntax | NOT VERIFIED | Workflow added; awaiting result |
| Admin API / migration 0004 | PostgreSQL + integration tests | NOT VERIFIED | Latest admin changes were added after backend baseline |
| Docker API image | Docker build | NOT VERIFIED | Added to latest backend workflow |
| Curriculum seed | Idempotent double-run | NOT VERIFIED | Added to latest backend workflow |
| Dependency audit | pip-audit and web source tests | NOT VERIFIED | New security workflow added |
| End-to-end | Parent login through child lesson and report | NOT VERIFIED | Mobile/backend integration not complete |
| Production deployment | Staging/production | DEFERRED | No target infrastructure or authorization |

## Pending admin backend test scenarios

- Argon2id admin password hashing and validation.
- Admin session creation, digest-only persistence, authentication and revocation.
- Admin curriculum list/create/update/archive routes.
- Admin route access denied without a valid admin session.
- PostgreSQL migration to `0004_admin_console`.

## Historical CI findings

- Replaced deprecated synchronous TestClient usage with HTTPX ASGI transport.
- Corrected model forward references, Ruff import order and style issues.
- Verified migrations through revision 0003 against PostgreSQL 16, not SQLite alone.
- Corrected Flutter Material import deprecation for Flutter 3.50 and fixed small-screen practice page overflow.

Do not infer completion of untested product functions from successful baseline tests.

## Groq provider integration tests (added after the last verified CI baseline)

- Provider success/request payload/usage parsing: added, NOT VERIFIED by GitHub Actions yet.
- Free-tier HTTP 429 mapping: added, NOT VERIFIED by GitHub Actions yet.
- Upstream error sanitization: added, NOT VERIFIED by GitHub Actions yet.
- Malformed response handling: added, NOT VERIFIED by GitHub Actions yet.
- Tutor API explicit parent consent and omission of child profile identifiers: added, NOT VERIFIED by GitHub Actions yet.
- Live Groq API call: BLOCKED until an operator creates a Groq API key and configures `GROQ_API_KEY` in the backend environment.
