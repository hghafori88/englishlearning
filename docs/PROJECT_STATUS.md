# Project Status

**Last updated:** 2026-12-20  
**Current milestone:** Milestone 3 — Backend domain foundation  
**Overall status:** IN PROGRESS

## Verified repository facts

- Repository: `hghafori88/englishlearning`
- Default branch: `main`
- Working branch: `work/bootstrap-foundation`
- Repository write permission: verified.
- Initial repository state: empty before bootstrap.
- Initial baseline commit on main: `71f7a4efe5923cf1824fd73927140fc7ffdf14c3`.
- Current work remains on the feature branch; main has not been overwritten or force-pushed.

## Milestone status

| Milestone | Status | Evidence / notes |
|---|---|---|
| 0. Repository assessment | PASS | Repository metadata, permissions, and empty starting state verified |
| 1. Technical specification | IN PROGRESS | Baseline PRD and architecture/security/AI/curriculum specs added; full detailed specs remain |
| 2. Infrastructure foundation | PASS (backend CI foundation) | FastAPI bootstrap, Docker/Compose definitions, CI and PostgreSQL CI service added; Docker image itself not built |
| 3. Backend development | IN PROGRESS | Health endpoints and initial Parent/Child/Consent ORM models added; authentication and product APIs remain |
| 4. Database implementation | IN PROGRESS | Initial schema and Alembic migration applied successfully to PostgreSQL 16 in CI; full product schema and operational backup/recovery remain |
| 5. AI platform | NOT STARTED | Provider contract is documented; no provider adapter is implemented |
| 6. Learning engine | NOT STARTED | Learning evidence model documented; engine is not implemented |
| 7. Flutter mobile | NOT STARTED | No Flutter app yet |
| 8. Parent web | NOT STARTED | No parent web app yet |
| 9. Admin web | NOT STARTED | No admin web app yet |
| 10. Integration | NOT STARTED | No complete parent-child learning flow yet |
| 11. Quality assurance | IN PROGRESS | Backend CI, Ruff, seven tests, and PostgreSQL migration verified; other test categories remain |
| 12. CI/CD and deployment | IN PROGRESS | Backend workflow verified; release workflows, Docker build, staging and production remain |

## Implemented code

- FastAPI application with versioned root/liveness/readiness routes.
- Environment-backed settings and configurable CORS origins.
- Async SQLAlchemy engine and database ping.
- Parent, Child, and ConsentRecord SQLAlchemy models.
- Initial Alembic migration with PostgreSQL 16 execution in CI.
- Composite database constraint preventing a different parent from registering consent for another parent's child.
- Initial health and database model tests.
- Dockerfile, local PostgreSQL/API Compose definition, and backend GitHub Actions workflow.

## Verified CI evidence

Latest migration-enabled run:
- Workflow: [Backend CI run 50553828061](https://github.com/hghafori88/englishlearning/actions/runs/50553828061)
- Tested commit: `5a5a091bfbce67fe60ac36a76c840b088f0f74dd`
- PostgreSQL 16 service startup: PASS
- Dependency installation: PASS
- Alembic upgrade and current revision: PASS
- Ruff: PASS
- Pytest: 7 passed in 0.56 seconds
- Workflow conclusion: success

Later documentation-only commits were added after this tested code commit. The current head has not yet been rerun as a whole after every later documentation update.

## Known implementation limits

- OTP authentication, session tokens, real phone encryption/HMAC key handling, and rate limiting are not implemented.
- Child profile APIs and ownership-scoped application services are not implemented.
- Curriculum, assessments, lesson progression, learning memory, review scheduler, gamification and parent reports are not implemented.
- AI provider adapters and external service integration are not implemented.
- Flutter, parent web, and admin web applications are not implemented.
- Docker image build, full Compose runtime, staging, production deployment, monitoring, and backups are not verified.

## External dependencies and constraints

- SMS/OTP delivery requires a provider and credentials.
- Real ASR/TTS/LLM/pronunciation assessment requires provider credentials and validation.
- iOS build/signing requires macOS and Xcode.
- Production infrastructure and secrets are not configured.
- The canonical PRD was not present in the initially empty repo; `docs/product/PRD.md` is reconstructed from approved decisions already available to this engineering workspace.

## Immediate next work

1. Complete parent OTP authentication security primitives and API.
2. Implement parent-owned child profile CRUD and consent APIs with negative cross-tenant tests.
3. Add curriculum and learning-event persistence.
4. Implement provider-neutral AI interfaces and deterministic test adapters.
5. Add Flutter child app and Persian RTL parent web app.
6. Continue CI coverage as each vertical slice is added.
