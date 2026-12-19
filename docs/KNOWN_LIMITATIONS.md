# Known Limitations

## Initial bootstrap

- Only API liveness and database readiness endpoints are implemented.
- No parent authentication or OTP delivery is implemented yet.
- No child profile, curriculum, lesson, assessment, learning memory, gamification, or reporting APIs exist yet.
- No database tables or Alembic migrations exist yet.
- No external AI provider is integrated.
- No Flutter or web application has been added yet.
- No application build or automated test has been executed in this workspace.
- No staging or production deployment exists.

## External dependencies

- Real SMS delivery requires a selected provider and credentials.
- Real ASR/TTS/LLM/pronunciation assessment requires provider credentials and validation.
- iOS build and signing requires macOS/Xcode plus Apple signing configuration.
- Production deployment requires infrastructure, secrets, and explicit authorization.

## Product/privacy review

Before launch, obtain jurisdiction-specific legal review of child privacy obligations, consent, data retention, audio handling, and parental rights. Architecture controls do not replace legal advice.
