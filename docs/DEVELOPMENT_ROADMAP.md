# Development Roadmap

The roadmap is dependency-ordered. Parallel work should begin only after contracts between modules are stable.

## Phase A — Foundation
- [x] Assess repository and permissions.
- [x] Initialize version control and baseline project structure.
- [x] Add FastAPI health endpoints and backend test foundation.
- [x] Add Docker and CI definitions.
- [x] Verify Ruff and backend tests in GitHub Actions.
- [x] Apply first Alembic migration to PostgreSQL 16 in CI.
- [ ] Add Docker image build and full Compose smoke test.

## Phase B — Backend and data
- [x] Add SQLAlchemy Parent, Child, and ConsentRecord models.
- [x] Add initial Alembic migration and PostgreSQL CI validation.
- [ ] Add cryptographic phone lookup/encryption services and key management abstraction.
- [ ] Implement parent OTP authentication (provider abstraction; no fake SMS delivery).
- [ ] Implement secure sessions, refresh, logout, and throttling.
- [ ] Implement parent-child CRUD and ownership authorization.
- [ ] Implement consent APIs and auditable revocation.
- [ ] Implement curriculum, objectives, lessons, activities, stories, and content versioning.
- [ ] Implement assessment events, mastery evidence, review scheduling, and progress.
- [ ] Implement parent reporting, time controls, audit, export, and deletion workflows.
- [ ] Add integration and tenant-isolation tests.

## Phase C — AI and learning science
- [ ] Define provider-neutral ASR, TTS, LLM, pronunciation, and optional embedding contracts in code.
- [ ] Add deterministic local adapters for automated tests.
- [ ] Add provider configuration, budgets, timeouts, retries, and usage accounting.
- [ ] Implement safe, bounded conversational teaching.
- [ ] Implement learning memory with purpose limitation and parent controls.
- [ ] Implement adaptive review and evidence-based skill progression.

## Phase D — User applications
- [ ] Build Flutter child experience for Android and iOS.
- [ ] Implement content-first activities that remain usable without AI.
- [ ] Build Persian RTL parent web application.
- [ ] Build access-controlled administration web application.
- [ ] Integrate all applications with the versioned API.

## Phase E — Release readiness
- [ ] Add end-to-end tests for parent and child journeys.
- [ ] Run security, privacy, dependency, and performance reviews.
- [ ] Verify Android release build.
- [ ] Verify iOS build on macOS/Xcode.
- [ ] Prepare staging deployment, backup, monitoring, and rollback.
- [ ] Complete release report with explicit PASS/FAIL/BLOCKED/NOT VERIFIED statuses.
