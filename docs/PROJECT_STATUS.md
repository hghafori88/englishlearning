# Project Status

**Last updated:** 2026-12-20  
**Current milestone:** Milestone 9 — Admin web foundation and integration  
**Overall status:** IN PROGRESS — NOT PRODUCTION READY

## Repository and workflow

- Repository: `hghafori88/englishlearning`
- Working branch: `work/bootstrap-foundation`
- Initial repository state was empty; GitHub read/write access was verified.
- `main` remains the initialized baseline; development changes are on the feature branch.
- No production deployment has been attempted.
- Multi-agent spawning was not available through the execution environment; responsibilities were handled as separate engineering workstreams.

## Milestone status

| Milestone | Status | Evidence / notes |
|---|---|---|
| 0. Repository assessment | PASS | Empty starting state and repository permissions verified |
| 1. Technical specification | IN PROGRESS | Reconstructed approved product baseline and architecture/security/AI/curriculum specs exist; full product/UX specification still needs review |
| 2. Infrastructure foundation | IN PROGRESS | FastAPI, PostgreSQL, Alembic and CI exist; latest Docker image build workflow has not yet been verified |
| 3. Backend development | IN PROGRESS | Parent OTP/session, child profile/consent, learning read APIs, and admin auth/content APIs implemented; latest admin increment awaits full CI verification |
| 4. Database implementation | IN PROGRESS | Migrations 0001–0003 verified on PostgreSQL 16; migration 0004 adds admin users/sessions and awaits CI verification |
| 5. AI platform | IN PROGRESS | Provider-neutral ASR/TTS/LLM/pronunciation interfaces, timeout and usage hook exist; no real provider adapter or persistent budget enforcement |
| 6. Learning engine | IN PROGRESS | Evidence ledger, initial mastery gate, review scheduler and parent progress APIs exist; activity delivery and trusted assessment evaluator remain |
| 7. Flutter mobile | IN PROGRESS | Offline touch-based mini-lesson implemented; Flutter analysis and widget test passed in a runner; Android APK and iOS build still require final verification |
| 8. Parent web | IN PROGRESS | Persian RTL parent login/profile/consent/progress UI and API client implemented; five Node API-client tests passed; end-to-end browser flow not verified |
| 9. Admin web | IN PROGRESS | Persian RTL admin sign-in and curriculum CRUD UI/API implemented; its CI and backend admin migration tests await verification |
| 10. Integration | NOT VERIFIED | No complete tested parent-to-child learning journey across web, backend, and mobile |
| 11. Quality assurance | IN PROGRESS | Backend base suite previously passed 31 tests; latest admin/security increments and new workflows need final CI results |
| 12. CI/CD and deployment | IN PROGRESS | Backend, Android, iOS, parent-web, admin-web and dependency-audit workflows added; staging/production are not configured |

## Implemented backend capabilities

- FastAPI under `/api/v1`, health and database-readiness routes.
- Async SQLAlchemy and Alembic migration chain `0001_initial_schema` through `0004_admin_console`.
- Parent OTP challenge issuance/verification service, parent session creation/authentication/revocation.
- HMAC phone lookup, Fernet phone encryption, OTP verifier digest and session token digest.
- OTP request throttling, challenge expiry and bounded failed attempts.
- Fail-closed SMS adapter; no code is claimed to be sent without a configured provider.
- Parent-owned child profile create/list/read/update/deactivate endpoints.
- Parent consent history endpoints, with composite DB ownership constraints.
- Curriculum objective listing and child learning progress / due-review read endpoints.
- Evidence ledger distinguishes presentation, completion, correctness, repeated success, delayed recall and transfer.
- Deterministic initial review intervals and documented mastery gate.
- Separate Argon2id admin password authentication, opaque revocable admin sessions, and content-admin role enforcement.
- Admin curriculum objective list/create/update/archive API.
- Admin account bootstrap script that refuses to overwrite an existing username.

## Implemented client applications

### Flutter child app
- English-first child home page and short offline touch mini-lesson.
- Three starter questions covering greetings, colours and animals.
- Retry after an incorrect answer and supportive feedback.
- Responsive/scrollable practice layout.
- No network, microphone or AI provider required for the starter activity.
- Not yet connected to parent login, child selection, backend progress sync, audio, stories or AI conversation.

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
- Admin account management, content approval workflows, lesson/activity/story/game authoring, provider configuration, and analytics remain pending.

## Verified CI evidence

### Backend baseline
- Run: [Backend CI 50555307091](https://github.com/hghafori88/englishlearning/actions/runs/50555307091)
- Tested commit: `1d7b2fb8a0a78e88f1fd19b97db3dac5edc4f631`
- PostgreSQL 16 migration through revision 0003: PASS.
- Ruff: PASS.
- Pytest: 31 passed in 1.29 seconds.
- This is evidence for the code at that commit only; migration 0004 and later admin changes must pass a newer run.

### Client baselines
- Parent web: five Node API-client tests and syntax checks passed in its CI run.
- Flutter: analysis and widget test succeeded in a CI runner after layout fixes; Android release APK and iOS no-code-sign build need final workflow confirmation.
- Admin web: tests/workflow added; not yet marked PASS.

## External dependencies and constraints

- Real SMS delivery provider and credentials are not configured.
- GroqCloud is integrated but no API key is configured; real ASR/TTS/pronunciation providers are not configured.
- Managed KMS/secret storage and key rotation are not implemented.
- iOS signing and App Store release require Apple credentials and release configuration.
- Production infrastructure, domain/TLS, backups, monitoring and deployment authorization are not configured.
- Login rate limiting at the edge, MFA for administrators, full audit/retention/deletion operations and independent security review remain required.
- The canonical PRD was not present in the initially empty repository. `docs/product/PRD.md` is reconstructed from approved decisions already available to this engineering workspace.

## Immediate next work

1. Verify the newest backend CI run with migration 0004, admin API tests, Groq adapter/tutor tests, idempotent curriculum seed and Docker build.
2. Verify Android APK and iOS no-code-sign build.
3. Verify admin web and dependency security audit workflows.
4. Add trusted activity evaluation and content-delivery APIs.
5. Connect Flutter parent gate/child selection and synchronize real learning evidence.
6. Implement lesson/activity/story/game authoring and parent reports/time controls.
7. Perform end-to-end, child privacy, security, performance and deployment reviews.
