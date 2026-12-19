# Requirements Traceability

This baseline map links approved requirements to implementation targets and verification work. A target path is not evidence that the feature is already implemented.

| Requirement ID | Requirement | Planned implementation | Verification |
|---|---|---|---|
| PRD-ARCH-01 | Modular monolith backend | `backend/app/` domain modules | API and import-boundary tests |
| PRD-AUTH-01 | Parent-only OTP authentication | `backend/app/auth/` | OTP expiry, replay, throttling, session and authorization tests |
| PRD-CHILD-01 | Multiple independent child profiles | `backend/app/children/` | Parent-child ownership tests |
| PRD-CURR-01 | Structured age-appropriate curriculum | `curriculum/`, `backend/app/curriculum/` | Curriculum schema and publishing tests |
| PRD-LEARN-01 | Adaptive learning with evidence | `backend/app/learning/` | Progress, retention, and transfer tests |
| PRD-AI-01 | Provider-independent AI gateway | `ai/gateway/` | Contract and adapter tests |
| PRD-AUDIO-01 | ASR, TTS, and pronunciation interfaces | `ai/providers/` | Child-safe audio and provider failure tests |
| PRD-MOB-01 | Flutter Android/iOS child app | `apps/mobile/` | Flutter analysis, widget and platform builds |
| PRD-WEB-01 | Persian RTL parent dashboard | `apps/parent-web/` | RTL, responsive, browser and API integration tests |
| PRD-ADMIN-01 | Access-controlled admin web | `apps/admin-web/` | Role authorization and browser tests |
| PRD-PRIV-01 | Parent consent, data controls, deletion | `backend/app/privacy/` | Consent, export, deletion, retention and access tests |
| PRD-OFFLINE-01 | Basic offline-capable activities | `apps/mobile/` | Offline/online state and sync tests |
| PRD-GAME-01 | Non-competitive rewards and activities | `backend/app/gamification/`, `apps/mobile/` | Reward ledger and no-leaderboard acceptance tests |

## Implemented and verified at baseline

- Repository initialization: verified through GitHub.
- API liveness route: code added; test execution pending.
- Database readiness route: code added; database execution pending.
- CI workflow: configuration added; GitHub Actions execution pending.

All remaining rows are planned, not complete.
