# Changelog

## Unreleased — work/bootstrap-foundation

### Added
- GroqCloud text LLM provider adapter using the OpenAI-compatible API and configurable model.
- Parent-authenticated child tutor endpoint requiring explicit personalization consent, bounded prompt/output, safe error handling, and no child profile identifiers in provider context.
- Mock-transport tests for Groq success, rate limits, upstream failures, malformed responses, and tutor consent gating.
- FastAPI backend foundation, health/readiness endpoints, async PostgreSQL persistence and Alembic migration chain.
- Parent OTP authentication primitives and APIs, opaque revocable parent sessions, and fail-closed SMS adapter.
- Parent-owned child profiles, parent consent history, and cross-parent data isolation checks.
- Learning objectives, evidence ledger, progress state, initial mastery gate and spaced-review scheduler.
- Provider-neutral AI Gateway contracts for ASR, TTS, LLM and pronunciation assessment, including timeout handling and usage hook.
- Flutter child app starter with offline touch-based mini-lesson.
- Persian RTL parent web starter for OTP login, child management, consent and learning-evidence view.
- Separate Argon2id admin authentication and curriculum objective management APIs.
- Persian RTL admin web starter for curriculum objectives.
- GitHub Actions workflows for backend, Android, iOS, parent web, admin web and dependency auditing.
- Architecture, database, curriculum, security, admin, testing and operations documentation.

### Changed
- Flutter application migrated from the deprecated SDK Material import to the standalone `material_ui` package for the selected Flutter stable toolchain.
- Flutter practice page made scrollable to support shorter device heights.
- Backend CI now includes curriculum seed idempotency validation and Docker image build steps.

### Limitations
- External SMS and AI providers are not configured.
- Flutter mobile is not yet integrated with parent authentication or backend learning synchronization.
- Parent/admin browser sessions are currently held in memory only.
- Full content authoring, activity evaluation, parent controls, data export/deletion, production monitoring and deployment remain unfinished.
- Latest admin migration/API, APK/iOS builds, Docker image build and security audit require successful CI verification before release.
