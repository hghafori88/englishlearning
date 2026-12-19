# Development Roadmap

The roadmap is dependency-ordered. Parallel work should begin only after contracts between modules are stable.

## Phase A — Foundation
- [x] Assess repository and permissions.
- [x] Initialize version control and baseline project structure.
- [x] Add FastAPI health endpoints and backend test foundation.
- [x] Add Docker and CI definitions.
- [x] Verify Ruff and backend tests in GitHub Actions.
- [x] Apply Alembic migrations to PostgreSQL 16 in CI.
- [ ] Add Docker image build and full Compose smoke test.

## Phase B — Backend and data
- [x] Add Parent, Child, Consent, OTP Challenge, Parent Session models.
- [x] Add initial Alembic migrations and PostgreSQL CI validation.
- [x] Add phone HMAC lookup, phone encryption, OTP verifier and session digest primitives.
- [x] Implement parent OTP challenge and session service with fail-closed SMS adapter.
- [x] Implement parent-owned child profile APIs and consent history.
- [x] Add negative cross-parent access tests.
- [x] Add learning objectives, evidence ledger, progress state and deterministic review schedule.
- [x] Add parent APIs for curriculum objectives, progress and due reviews.
- [ ] Add cryptographic KMS/secret management and key rotation.
- [ ] Integrate a real SMS delivery provider.
- [ ] Implement activity delivery and trusted assessment endpoints.
- [ ] Implement parent reports, time controls, audit, export and deletion workflows.
- [ ] Add full data export/deletion and retention tests.

## Phase C — AI and learning science
- [x] Define provider-neutral ASR, TTS, LLM, and pronunciation contracts.
- [x] Add timeout handling, usage hook and deterministic tests for provider availability/failure.
- [ ] Implement persistent AI usage/cost accounting and budget enforcement.
- [ ] Integrate and validate at least one real AI provider.
- [ ] Implement safety filters and controlled conversational teaching.
- [ ] Implement learning memory with purpose limitation and parent controls.
- [ ] Calibrate mastery and review policies using specialist review and pilot evidence.

## Phase D — User applications
- [x] Add Flutter child app starter with offline touch-based practice.
- [ ] Verify Flutter analysis, widget tests and Android release build in CI.
- [ ] Verify iOS no-code-sign build on macOS/Xcode.
- [ ] Build Persian RTL parent web application.
- [ ] Build access-controlled administration web application.
- [ ] Integrate apps with the versioned backend API.
- [ ] Add child-safe audio recording/playback and permissions.

## Phase E — Release readiness
- [ ] Add end-to-end tests for parent and child journeys.
- [ ] Run security, privacy, dependency and performance reviews.
- [ ] Verify reproducible Android release build and signing setup.
- [ ] Verify iOS release build and signing setup.
- [ ] Prepare staging deployment, backup, monitoring and rollback.
- [ ] Complete release report with explicit PASS/FAIL/BLOCKED/NOT VERIFIED statuses.
