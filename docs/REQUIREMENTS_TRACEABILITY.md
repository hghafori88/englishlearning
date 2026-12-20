# Requirements Traceability

This map links approved requirements to code targets and verification. A planned path is not evidence that a feature is complete.

| Requirement ID | Requirement | Implementation | Verification / status |
|---|---|---|---|
| PRD-ARCH-01 | Modular monolith backend | `backend/app/` | FastAPI foundation and modular boundaries exist |
| PRD-AUTH-01 | Parent-only OTP authentication | `backend/app/auth/`, `backend/app/api/auth.py` | OTP service/session APIs; fail-closed without SMS provider; baseline CI tests PASS |
| PRD-CHILD-01 | Multiple independent child profiles | `backend/app/models/child.py`, `backend/app/api/children.py` | CRUD, deactivation, ownership tests PASS in backend baseline |
| PRD-CONSENT-01 | Parent consent records | `backend/app/models/consent.py`, child API | Purpose/version history and parent-child DB constraint; baseline tests PASS |
| PRD-CURR-01 | Structured age-appropriate curriculum | `curriculum/seed/initial_objectives.json`, learning objective model | Starter seed and list API; specialist curriculum validation pending |
| PRD-LEARN-01 | Adaptive learning with evidence | `backend/app/learning/`, learning tables/API | Evidence categories, mastery gate and review scheduler tested in baseline CI; evaluator integration pending |
| PRD-AI-01 | Provider-independent AI gateway | `backend/app/ai/` | GroqCloud GPT-OSS 20B adapter and consent-gated tutor route added; mock tests added; live API key verification pending |
| PRD-AUDIO-01 | ASR, TTS, pronunciation interfaces | `backend/app/ai/contracts.py` | Protocols defined; provider adapters and child speech validation pending |
| PRD-MOB-01 | Flutter Android/iOS child app | `apps/mobile/` | Offline touch mini-lesson; analysis/widget test passed in a runner; release build status pending |
| PRD-WEB-01 | Persian RTL parent dashboard | `apps/parent-web/` | OTP/profile/consent/progress UI and API client; five Node client tests passed; end-to-end browser flow pending |
| PRD-ADMIN-01 | Access-controlled admin web | `apps/admin-web/`, `backend/app/admin/`, admin API | Argon2id admin auth and curriculum CRUD implemented; latest DB migration/API test verification pending |
| PRD-PRIV-01 | Parent consent, data controls, deletion | `backend/app/models/consent.py`, `backend/app/api/children.py` | Consent history/ownership PASS; export/deletion/retention/security operations pending |
| PRD-OFFLINE-01 | Basic offline-capable activities | `apps/mobile/lib/main.dart` | Local touch lesson has no network dependency; broader offline content/sync pending |
| PRD-GAME-01 | Non-competitive rewards and activities | Future mobile/gamification modules | NOT IMPLEMENTED; no leaderboard |

## Verified implementation evidence

- Repository bootstrap and write access: verified.
- Backend baseline migrations through 0003 and 31 pytest tests: PASS on PostgreSQL 16/GitHub Actions at the documented commit.
- Parent web: five Node API-client tests and syntax checks PASS.
- Flutter: analysis and widget test PASS in a runner; APK/iOS build awaiting final verification.
- Admin API migration 0004 and tests: pending newer CI result.

All other requirements remain pending or partially implemented.
