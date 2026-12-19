# Project Status

**Last updated:** 2026-12-20  
**Current milestone:** Milestone 7 — Flutter mobile foundation  
**Overall status:** IN PROGRESS

## Repository and workflow

- Repository: `hghafori88/englishlearning`
- Working branch: `work/bootstrap-foundation`
- Main branch has not been overwritten or force-pushed.
- Work was started from an empty repository after verifying GitHub read/write access.
- Native Android/iOS platform wrappers are generated from the Flutter SDK in CI and via bootstrap scripts; generated native folders are not currently committed.

## Milestone status

| Milestone | Status | Evidence / notes |
|---|---|---|
| 0. Repository assessment | PASS | Empty starting state and repository permissions verified |
| 1. Technical specification | IN PROGRESS | Baseline PRD and architecture/security/AI/curriculum specs added; deeper product design remains |
| 2. Infrastructure foundation | PASS (backend CI foundation) | FastAPI, PostgreSQL service, Alembic and Backend CI verified; Docker image/Compose runtime not verified |
| 3. Backend development | IN PROGRESS | Parent OTP/session, child profile/consent, and learning read APIs exist; production SMS and remaining business modules remain |
| 4. Database implementation | IN PROGRESS | Initial schema through learning engine migrations applied to PostgreSQL 16 in CI; full product schema and operational backup/recovery remain |
| 5. AI platform | IN PROGRESS | Provider-neutral ASR/TTS/LLM/pronunciation contracts and timeout/usage hooks implemented; no real provider adapter or persistent cost accounting |
| 6. Learning engine | IN PROGRESS | Evidence ledger, mastery gate, review scheduler and parent read APIs implemented; activity evaluator/content platform remains |
| 7. Flutter mobile | IN PROGRESS | Offline touch-based mini-lesson and Android/iOS CI workflows added; build/analyze/test verification pending |
| 8. Parent web | NOT STARTED | No parent web application yet |
| 9. Admin web | NOT STARTED | No administration web application yet |
| 10. Integration | NOT STARTED | No complete parent-to-child application flow yet |
| 11. Quality assurance | IN PROGRESS | Backend migration-enabled CI passes; Flutter CI pending; web, end-to-end, security and performance suites remain |
| 12. CI/CD and deployment | IN PROGRESS | Backend and mobile workflows defined; production/staging, Docker release and deployment remain |

## Implemented backend capabilities

- FastAPI under `/api/v1`, health and database-readiness routes.
- Async SQLAlchemy and Alembic migrations through revision `0003_learning_engine`.
- Parent OTP challenge issuance/verification service, session creation, session authentication and revocation.
- HMAC-based phone lookup, Fernet phone encryption, OTP verifier digest and session token digest.
- OTP request throttling, expiry, attempt limit, fail-closed delivery when no real SMS provider is configured.
- Parent-owned child profile create/list/read/update/deactivate endpoints.
- Parent consent history endpoints, with composite DB ownership constraints.
- Curriculum objective listing and child learning progress / due-review read endpoints.
- Evidence ledger distinguishing presentation, completion, correctness, repeated success, delayed recall and transfer.
- Deterministic review intervals (1, 3, 7, 14, 30 days) and a documented initial mastery gate.

## AI foundation

- Provider protocols for ASR, TTS, LLM and pronunciation assessment.
- Async timeout handling and optional usage recorder hook.
- Missing provider fails closed; no fake AI text/audio is returned.
- No external AI vendor is integrated yet; usage recorder persistence, budgets, retry/circuit-breaker policy, child safety moderation and real provider validation remain.

## Verified backend CI

Latest backend workflow:
- Run: [Backend CI 50555307091](https://github.com/hghafori88/englishlearning/actions/runs/50555307091)
- Tested commit: `1d7b2fb8a0a78e88f1fd19b97db3dac5edc4f631`
- PostgreSQL 16 service: PASS
- Alembic upgrade/current: PASS
- Ruff: PASS
- Pytest: **31 passed in 1.29 seconds**
- Overall workflow: SUCCESS

## External dependencies and constraints

- Real SMS delivery provider and credentials are not configured.
- Real ASR/TTS/LLM/pronunciation providers are not configured.
- Encryption/HMAC secrets are environment-configured; managed KMS/secret storage and rotation are not implemented.
- iOS no-code-sign build requires a macOS runner; a macOS workflow has been added but is not yet verified.
- Production infrastructure, domain/TLS, backups, monitoring and deployment authorization are not configured.
- The canonical PRD was not present in the initially empty repository. `docs/product/PRD.md` is reconstructed from approved decisions already available to this engineering workspace.

## Immediate next work

1. Complete Flutter Android and iOS CI verification.
2. Build the Persian RTL parent web application against the implemented API.
3. Add activity/curriculum delivery and trusted assessment evaluation endpoints.
4. Implement one validated AI provider adapter only after credentials and provider evaluation are available.
5. Add admin content authoring and publishing controls.
6. Add full integration tests, security review, Docker runtime validation and staging preparation.
