# Test Report

**Reporting date:** 2026-12-20

## Latest verified backend and database CI

- Workflow: [Backend CI run 50553828061](https://github.com/hghafori88/englishlearning/actions/runs/50553828061)
- Commit tested: `5a5a091bfbce67fe60ac36a76c840b088f0f74dd`
- Environment: GitHub-hosted Ubuntu runner, Python 3.12.16, PostgreSQL 16 service, pytest 8.4.2.
- Dependency installation: PASS.
- PostgreSQL service initialization: PASS.
- Alembic `upgrade head`: PASS.
- Alembic `current`: PASS.
- Ruff static analysis: PASS — `All checks passed!`
- Pytest: PASS — 7 passed in 0.56 seconds.
- Overall workflow conclusion: SUCCESS.

## Test coverage

| Test | Purpose | Result |
|---|---|---|
| `test_liveness_returns_service_metadata` | Liveness response metadata | PASS |
| `test_root_exposes_health_path` | Service root endpoint | PASS |
| `test_readiness_returns_200_when_database_is_available` | Readiness succeeds on available DB dependency | PASS |
| `test_readiness_returns_503_when_database_is_unavailable` | Readiness fails closed on DB error | PASS |
| `test_parent_can_own_multiple_children_and_record_consent` | Parent-child relationship and consent persistence | PASS |
| `test_consent_cannot_be_recorded_by_a_different_parent` | Composite owner constraint | PASS |
| `test_phone_lookup_hash_must_be_unique` | Unique parent phone lookup digest | PASS |

The model tests use SQLite with foreign-key enforcement. The migration itself was applied to a real PostgreSQL 16 service in GitHub Actions.

## Other checks

| Check | Environment | Result | Notes |
|---|---|---|---|
| GitHub repository access and branch creation | GitHub connector | PASS | Read and write access verified |
| Docker image build | Not executed | NOT VERIFIED | Docker build step not yet in CI |
| Full Docker Compose runtime | Not executed | NOT VERIFIED | Compose file exists; stack not launched |
| Flutter analysis/tests | Not executed | NOT VERIFIED | Flutter application not yet added |
| Android release build | Not executed | NOT VERIFIED | No Flutter project yet |
| iOS build/signing | Not executed | NOT VERIFIED | Requires macOS/Xcode and signing setup |
| Web frontend build/tests | Not executed | NOT VERIFIED | Web apps not yet added |
| End-to-end parent/child journey | Not executed | NOT VERIFIED | Product APIs/apps remain incomplete |
| Security/dependency scanning | Partial | NOT VERIFIED | No complete security workflow/review yet |
| Production deployment | Not attempted | DEFERRED | No production infrastructure or authorization |

## Historical CI findings

- Initial TestClient use emitted a Starlette deprecation warning; tests were rewritten to use HTTPX ASGI transport.
- Ruff identified unresolved model type references and an import-order issue; both were corrected before the successful PostgreSQL-enabled CI run.
- GitHub Actions were upgraded to v7 releases for checkout and setup-python.

Do not infer completion of untested product functions from successful health/model tests.
