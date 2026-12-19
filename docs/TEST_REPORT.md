# Test Report

**Reporting date:** 2026-12-20

## Latest verified backend CI

- Workflow: [Backend CI run 50555307091](https://github.com/hghafori88/englishlearning/actions/runs/50555307091)
- Commit tested: `1d7b2fb8a0a78e88f1fd19b97db3dac5edc4f631`
- Environment: GitHub-hosted Ubuntu runner, Python 3.12.16, PostgreSQL 16 service, pytest 8.4.2.
- Dependency installation: PASS.
- PostgreSQL service initialization: PASS.
- Alembic `upgrade head`: PASS.
- Alembic `current`: PASS.
- Ruff static analysis: PASS.
- Pytest: **31 passed in 1.29 seconds**.
- Overall workflow conclusion: SUCCESS.

## Backend test groups

| Test group | Coverage | Result |
|---|---|---|
| AI Gateway | Provider call, usage hook, missing-provider failure, timeout, empty LLM request | PASS |
| Auth API | Missing configuration fail-closed; invalid E.164 input | PASS |
| Auth crypto | Phone normalization, HMAC lookup, Fernet encryption/tamper detection, OTP verifier binding, session token digest | PASS |
| Auth service | OTP issue/verify, parent account creation, session authentication/revocation, request throttling, bounded wrong attempts | PASS |
| Child API | Authenticated child list/CRUD, consent history, no cross-parent reads/updates | PASS |
| Health API | Liveness/root and readiness success/failure | PASS |
| Learning engine | Completion vs mastery, required evidence gate, review intervals, failed response reset, owner scoping, score validation | PASS |
| Database models | Multiple child profiles, consent ownership constraint, unique parent lookup hash, OTP/session constraints | PASS |

## PostgreSQL migration verification

The CI migration step applied:
- `0001_initial_schema`
- `0002_auth_primitives`
- `0003_learning_engine`

The latest verified run reached the Alembic head on PostgreSQL 16 before running Ruff and pytest.

## Other checks

| Check | Result | Notes |
|---|---|---|
| Repository access and branch creation | PASS | GitHub read/write verified |
| Backend CI / tests | PASS | 31 tests |
| Docker image build | NOT VERIFIED | Docker build step not yet in CI |
| Full Docker Compose runtime | NOT VERIFIED | Compose defined, not started |
| Flutter Android analyze/tests/build | NOT VERIFIED | Workflow added; run pending |
| Flutter iOS build | NOT VERIFIED | macOS no-code-sign workflow added; run pending |
| Parent web build/tests | NOT VERIFIED | Parent web not implemented |
| Admin web build/tests | NOT VERIFIED | Admin web not implemented |
| End-to-end parent/child journey | NOT VERIFIED | Client apps and full learning activity APIs incomplete |
| Full security/dependency review | NOT VERIFIED | No complete security scan or independent review |
| Production deployment | DEFERRED | No production infrastructure or authorization |

## Historical CI findings

- Replaced deprecated synchronous TestClient usage with HTTPX ASGI transport.
- Corrected model forward references, Ruff import order, line-length and style issues.
- Verified Alembic migrations against a PostgreSQL 16 service rather than relying only on SQLite tests.
- Workflow uses current Node 24 compatible checkout/setup-python action releases.

Do not infer completion of untested product functions from successful health/model tests.
