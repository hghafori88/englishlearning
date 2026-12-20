# Test Report

**Reporting date:** 2026-12-20

## Latest verified backend CI

- Workflow: [Backend CI run 50558122889](https://github.com/hghafori88/englishlearning/actions/runs/50558122889)
- Commit tested: `b7ae141f2e0f067a2d1eab04bde036b7341e9c5d`
- Environment: GitHub-hosted Ubuntu runner, Python 3.12, PostgreSQL 16 service.
- Dependency installation: PASS.
- Alembic upgrade to current head, including migration `0004_admin_console`: PASS.
- Migration current revision check: PASS.
- Curriculum seed run twice (idempotency): PASS.
- Ruff: PASS — all checks passed.
- Pytest: PASS — 41 passed in 2.28 seconds.
- Docker API image build: PASS.
- Overall workflow: SUCCESS.

## Relevant AI provider tests included in the 41-test run

- Groq provider sends the expected OpenAI-compatible Chat Completions request.
- Groq response text and token usage are parsed into the provider-neutral result.
- Upstream HTTP 429 maps to a controlled free-tier rate-limit exception.
- Upstream error response bodies are not forwarded to the application.
- Malformed upstream responses fail closed.
- Tutor API rejects requests without explicit parent personalization consent.
- Tutor API uses the configured gateway and does not include child profile name in provider context.
- Gateway continues to reject requests when no LLM provider is configured and enforces timeouts.

These tests use deterministic HTTP mock transports and a fake provider. They verify the adapter contract and application behavior, not a live Groq account or live model response.

## Backend coverage

| Test group | Coverage | Latest result |
|---|---|---|
| AI Gateway | Provider call, usage hook, missing-provider failure, timeout, empty LLM request | PASS |
| Groq adapter | Request payload, response parsing, usage, 429, upstream failure, malformed response | PASS |
| Tutor API | Parent authentication, explicit consent gate, no profile-name injection | PASS |
| Parent auth | OTP crypto and service, token hashing, request throttling, logout/revocation | PASS |
| Child API | Authenticated child profile flows, consent history, no cross-parent access | PASS |
| Learning engine | Evidence distinctions, mastery gate, review intervals, failed response reset, owner scope | PASS |
| Database models | Parent/child/consent/OTP/session/admin constraints | PASS |
| Admin API | Admin login/session and curriculum management access controls | PASS |
| Health API | Liveness/root and readiness success/failure | PASS |

## Client verification

| Component | Check | Result | Notes |
|---|---|---|---|
| Parent web | Node built-in API client tests | PASS | Five tests in its prior CI run |
| Parent web | JavaScript syntax check | PASS | Prior CI run |
| Flutter mobile | Static analysis | PASS | Prior CI runner |
| Flutter mobile | Widget test | PASS | Prior CI runner |
| Flutter Android | Release APK build | NOT VERIFIED | Separate Android workflow result still required |
| Flutter iOS | No-code-sign build | NOT VERIFIED | macOS workflow result still required |
| Admin web | Node tests/syntax | NOT VERIFIED | Separate admin workflow result required |
| Live Groq API call | Real provider response | BLOCKED | No `GROQ_API_KEY` configured |
| End-to-end | Parent login through child lesson and report | NOT VERIFIED | Mobile/backend integration not complete |
| Production deployment | Staging/production | DEFERRED | No target infrastructure or authorization |

## Historical CI findings

- Replaced deprecated synchronous TestClient usage with HTTPX ASGI transport.
- Corrected model forward references, Ruff import order and style issues.
- Verified migrations through revision 0004 against PostgreSQL 16.
- Corrected Flutter Material import deprecation for Flutter 3.50 and fixed small-screen practice page overflow.

Do not infer completion of untested product functions from successful backend CI.
