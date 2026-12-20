# Project Status

**Last updated:** 2026-12-20  
**Current milestone:** Milestone 9 — Admin web foundation and integration  
**Overall status:** IN PROGRESS — NOT PRODUCTION READY

## Repository and workflow

- Repository: `hghafori88/englishlearning`
- Working branch: `work/bootstrap-foundation`
- Initial repository state was empty; GitHub read/write access is verified.
- `main` remains the initialized baseline; development changes are on the feature branch.
- No production deployment has been attempted.
- Multi-agent spawning was not available; responsibilities were handled as separate engineering workstreams.

## Latest verified backend CI

- Workflow run: [Backend CI 50558122889](https://github.com/hghafori88/englishlearning/actions/runs/50558122889)
- Tested commit: `b7ae141f2e0f067a2d1eab04bde036b7341e9c5d`
- PostgreSQL 16 migration to current head (including `0004_admin_console`): PASS.
- Curriculum seed run twice (idempotency): PASS.
- Ruff: PASS — all checks passed.
- Pytest: PASS — 41 passed in 2.28 seconds.
- Docker API image build: PASS.
- This verifies the backend source at the listed commit. Subsequent documentation-only commits do not change backend source.

## Milestone status

| Milestone | Status | Evidence / notes |
|---|---|---|
| 0. Repository assessment | PASS | Empty starting state and repository permissions verified |
| 1. Technical specification | IN PROGRESS | Approved product baseline reconstructed; remaining product/UX details need review |
| 2. Infrastructure foundation | IN PROGRESS | FastAPI, PostgreSQL, Alembic, Docker image build and CI verified; production deployment infrastructure absent |
| 3. Backend development | IN PROGRESS | Parent auth, child/consent, learning read APIs, admin auth/content APIs and consent-gated AI tutor endpoint implemented; activity evaluation and broader APIs remain |
| 4. Database implementation | IN PROGRESS | Migrations 0001–0004 verified on PostgreSQL 16; full retention/export/deletion and production operations remain |
| 5. AI platform | IN PROGRESS | Groq GPT-OSS 20B adapter and tutor endpoint implemented and mock-tested; live key/provider call not configured; ASR/TTS/pronunciation adapters remain |
| 6. Learning engine | IN PROGRESS | Evidence ledger, initial mastery gate and review scheduler exist; trusted activity evaluator and pilot calibration remain |
| 7. Flutter mobile | IN PROGRESS | Offline touch mini-lesson; Flutter analysis/widget test passed previously; Android/iOS builds need final verification; tutor endpoint not yet connected to mobile |
| 8. Parent web | IN PROGRESS | Persian RTL parent login/profile/consent/progress UI and API client; end-to-end browser flow not verified |
| 9. Admin web | IN PROGRESS | Persian RTL admin sign-in and curriculum CRUD; lesson/activity/story/game authoring remains |
| 10. Integration | NOT VERIFIED | No complete parent-to-child learning journey across web, backend, and mobile |
| 11. Quality assurance | IN PROGRESS | Latest backend CI: 41 passed, Ruff passed, PostgreSQL migration passed and Docker image built; full E2E/security/performance testing remains |
| 12. CI/CD and deployment | IN PROGRESS | CI workflows exist; staging/production are not configured |

## Implemented backend capabilities

- FastAPI under `/api/v1`, health and database-readiness routes.
- Async SQLAlchemy and Alembic migrations `0001_initial_schema` through `0004_admin_console`.
- Parent OTP challenge issuance/verification service, parent session creation/authentication/revocation.
- HMAC phone lookup, Fernet phone encryption, OTP verifier digest and session token digest.
- OTP request throttling, challenge expiry and bounded failed attempts.
- Fail-closed SMS adapter; no code is claimed to be sent without a configured provider.
- Parent-owned child profile create/list/read/update/deactivate endpoints.
- Parent consent history endpoints, with composite DB ownership constraints.
- Curriculum objective listing and child learning progress / due-review read endpoints.
- Evidence ledger distinguishes presentation, completion, correctness, repeated success, delayed recall and transfer.
- Deterministic initial review intervals and documented mastery gate.
- Separate Argon2id admin authentication, opaque revocable admin sessions, role enforcement and curriculum objective CRUD API.
- GroqCloud OpenAI-compatible text LLM adapter using `openai/gpt-oss-20b`.
- Parent-authenticated tutor endpoint at `POST /api/v1/children/{child_id}/ai/tutor`, requiring latest granted `personalization` consent.
- Tutor requests are bounded and omit child profile identifiers; conversations are not persisted by this endpoint.
- Provider timeout, missing configuration, upstream failure and free-tier rate-limit handling.

## Implemented client applications

### Flutter child app
- English-first child home page and short offline touch mini-lesson.
- Three starter questions covering greetings, colours and animals.
- Retry after an incorrect answer and supportive feedback.
- Responsive/scrollable practice layout.
- Not yet connected to parent login, child selection, backend progress sync, audio, stories or AI tutor.

### Parent web
- Persian RTL login screen for OTP.
- In-memory bearer session; no token in localStorage.
- Child profile create/list/deactivate and consent submission.
- Learning evidence counters and due-review summary.
- Correct 503 messaging when SMS is unavailable.

### Admin web
- Persian RTL admin login.
- In-memory admin session.
- Curriculum objective list/create/title-edit/archive.
- No default credentials; provision through server bootstrap script.
- Admin account management, content approval workflows, lesson/activity/story/game authoring, provider configuration and analytics remain pending.

## Latest external provider status

- Provider: GroqCloud.
- Model: `openai/gpt-oss-20b`.
- Free plan limits currently listed by Groq: 10 requests/minute, 100 requests/day, 8,000 tokens/minute and 200,000 tokens/day for this model.
- `GROQ_API_KEY` is not configured in the repository or server. A live API request has not been made.
- The API key must be stored server-side only; never in Flutter/web source or Git.
- Groq integration is text-only. ASR, TTS and validated pronunciation assessment are not provided by this adapter.

## External dependencies and constraints

- Real SMS delivery provider and credentials are not configured.
- Groq API key is required to activate live text generation.
- Real ASR/TTS/pronunciation providers are not configured.
- Managed KMS/secret storage and key rotation are not implemented.
- iOS signing and App Store release require Apple credentials and macOS/Xcode.
- Production infrastructure, domain/TLS, backups, monitoring and deployment authorization are not configured.
- Login rate limiting at the edge, MFA for administrators, full audit/retention/deletion operations and independent child-safety/security review remain required.
- The canonical PRD was not present in the initially empty repository. `docs/product/PRD.md` is reconstructed from approved decisions already available to this engineering workspace.

## Immediate next work

1. Configure Groq key in a trusted backend secret store and run one controlled live integration smoke test after parent consent.
2. Connect Flutter tutor experience through a secure child-session design; do not expose parent bearer tokens to the child app.
3. Add activity delivery and trusted assessment endpoints.
4. Implement parent reports/time controls and data export/deletion workflows.
5. Complete admin authoring for lessons, activities, stories and games.
6. Run end-to-end, child privacy, security, performance and deployment reviews.
