# API Contract Baseline

## Versioning

All application endpoints live under `/api/v1`. The current bootstrap exposes:

| Method | Path | Purpose | Status |
|---|---|---|---|
| GET | `/` | Service root and health URL | Implemented |
| GET | `/api/v1/health/live` | Process liveness and version | Implemented |
| GET | `/api/v1/health/ready` | Database dependency readiness | Implemented; requires reachable PostgreSQL |

## Planned domain groups

- `/auth` — parent OTP, session refresh, logout.
- `/parents` — parent account and preferences.
- `/children` — child profiles and ownership-scoped settings.
- `/consents` — parent consent records and version history.
- `/curriculum` — objectives, units, lessons, activities.
- `/learning` — events, evidence, skill state, review queue.
- `/assessments` — placement and skill checks.
- `/reports` — parent summaries and learning history.
- `/privacy` — export, retention, and deletion requests.
- `/admin` — restricted content and operational management.

Planned groups are not implemented endpoints. Contracts must be specified before implementation and added to OpenAPI.
