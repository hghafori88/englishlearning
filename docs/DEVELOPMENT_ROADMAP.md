# Development Roadmap

The roadmap is dependency-ordered. Parallel work should begin only after contracts between modules are stable.

## Phase A — Foundation
- [x] Assess repository and permissions.
- [x] Initialize version control and baseline project structure.
- [x] Add FastAPI health endpoints and backend test foundation.
- [x] Add Docker and CI definitions.
- [x] Verify baseline Ruff and backend tests in GitHub Actions.
- [x] Apply migrations through learning engine to PostgreSQL 16 in CI.
- [ ] Verify admin migration and latest Docker image build.
- [ ] Verify Compose runtime smoke test.

## Phase B — Backend and data
- [x] Parent, Child, Consent, OTP Challenge, Parent Session models and migrations.
- [x] Phone HMAC lookup, authenticated phone encryption, OTP verifier and session digest.
- [x] Parent OTP challenge/session service with fail-closed SMS adapter.
- [x] Parent-owned child profile APIs and consent history.
- [x] Negative cross-parent access tests.
- [x] Learning objectives, evidence ledger, progress state and deterministic review schedule.
- [x] Parent APIs for curriculum objectives, progress and due reviews.
- [x] Admin account/session model, Argon2id authentication and bootstrap CLI.
- [x] Admin curriculum objective list/create/update/archive endpoints.
- [ ] Verify migration 0004 and admin API tests on PostgreSQL-backed CI.
- [ ] Add login rate limiting, MFA and admin audit events.
- [ ] Integrate a real SMS delivery provider.
- [ ] Implement activity delivery and trusted assessment endpoints.
- [ ] Implement parent reports, time controls, audit, export and deletion workflows.
- [ ] Add full data export/deletion and retention tests.

## Phase C — AI and learning science
- [x] Define provider-neutral ASR, TTS, LLM and pronunciation contracts.
- [x] Add GroqCloud GPT-OSS 20B text generation adapter and consent-gated tutor API.
- [ ] Configure the real Groq API key in the backend secret store and verify a live request.
- [x] Add timeout handling, usage hook and deterministic tests for provider availability/failure.
- [ ] Implement persistent AI usage/cost accounting and budget enforcement.
- [ ] Integrate and validate at least one real AI provider.
- [ ] Implement child-safe prompting, moderation and controlled conversation.
- [ ] Implement learning memory with purpose limitation and parent controls.
- [ ] Calibrate mastery and review policies using specialist review and pilot evidence.

## Phase D — User applications
- [x] Add Flutter child app starter with offline touch-based practice.
- [x] Add Persian RTL parent web starter and API client.
- [x] Add Persian RTL admin web starter for curriculum objectives.
- [ ] Verify Android release build and iOS no-code-sign build.
- [ ] Connect Flutter parent gate, child selection and backend progress synchronization.
- [ ] Add persistent secure session storage and session renewal.
- [ ] Build full parent reports/time/privacy controls.
- [ ] Build admin user, lesson, activity, story and game management workflows.
- [ ] Add child-safe audio recording/playback and permissions.

## Phase E — Release readiness
- [ ] Add end-to-end tests for parent and child journeys.
- [ ] Run security, privacy, dependency and performance reviews.
- [ ] Verify reproducible Android release build and signing setup.
- [ ] Verify iOS release build and signing setup.
- [ ] Prepare staging deployment, backup, monitoring and rollback.
- [ ] Complete release report with explicit PASS/FAIL/BLOCKED/NOT VERIFIED statuses.
