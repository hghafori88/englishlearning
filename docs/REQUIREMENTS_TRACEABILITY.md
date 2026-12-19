# Requirements Traceability

This map links approved requirements to code targets and verification. A planned path is not evidence that a feature is complete.

| Requirement ID | Requirement | Implementation | Verification / status |
|---|---|---|---|
| PRD-ARCH-01 | Modular monolith backend | `backend/app/` | Initial FastAPI foundation exists; module boundaries still evolving |
| PRD-AUTH-01 | Parent-only OTP authentication | `backend/app/auth/` | NOT IMPLEMENTED |
| PRD-CHILD-01 | Multiple independent child profiles | `backend/app/models/child.py` | ORM relationship exists; profile APIs and ownership authorization NOT IMPLEMENTED |
| PRD-CONSENT-01 | Parent consent records | `backend/app/models/consent.py` | Model and owner-constrained FK implemented; APIs, policy version UX, and revocation workflow NOT IMPLEMENTED |
| PRD-CURR-01 | Structured age-appropriate curriculum | `curriculum/`, `backend/app/curriculum/` | Specification documented; implementation NOT STARTED |
| PRD-LEARN-01 | Adaptive learning with evidence | `backend/app/learning/` | Specification documented; implementation NOT STARTED |
| PRD-AI-01 | Provider-independent AI gateway | `ai/gateway/` | Specification documented; provider contracts/adapters NOT IMPLEMENTED |
| PRD-AUDIO-01 | ASR, TTS, and pronunciation interfaces | `ai/providers/` | NOT IMPLEMENTED |
| PRD-MOB-01 | Flutter Android/iOS child app | `apps/mobile/` | NOT IMPLEMENTED |
| PRD-WEB-01 | Persian RTL parent dashboard | `apps/parent-web/` | NOT IMPLEMENTED |
| PRD-ADMIN-01 | Access-controlled admin web | `apps/admin-web/` | NOT IMPLEMENTED |
| PRD-PRIV-01 | Parent consent, data controls, deletion | `backend/app/privacy/` | Partial schema baseline; cryptography, APIs, retention and deletion NOT IMPLEMENTED |
| PRD-OFFLINE-01 | Basic offline-capable activities | `apps/mobile/` | NOT IMPLEMENTED |
| PRD-GAME-01 | Non-competitive rewards and activities | `backend/app/gamification/`, `apps/mobile/` | NOT IMPLEMENTED |

## Verified implementation evidence

- Repository bootstrap and write access: verified.
- Health/readiness endpoints: 4 test cases PASS.
- Parent, Child, and ConsentRecord model constraints: 3 tests PASS.
- Initial PostgreSQL migration: PASS on PostgreSQL 16 in GitHub Actions.
- Ruff: PASS in the migration-enabled CI run.

All requirements not explicitly described as implemented above remain pending.
