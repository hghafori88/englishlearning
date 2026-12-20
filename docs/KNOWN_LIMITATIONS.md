# Known Limitations

## GroqCloud AI integration

- The Groq adapter and tutor endpoint are implemented and covered by deterministic mock tests.
- A real `GROQ_API_KEY` has not been supplied/configured; no live provider call has been verified.
- The integration is text-only. It does not provide ASR, TTS, embeddings, or validated pronunciation assessment.
- Groq's free plan is rate-limited and may change; it is not guaranteed free production capacity.
- The tutor endpoint requires a parent-authenticated session and explicit latest `personalization` consent. The current Flutter child application is not connected to this endpoint.
- The child-safety instruction is prompt-level guidance, not a substitute for robust output moderation, adversarial testing, parent controls, and human review.
- Conversation text is not persisted by this endpoint, but production request tracing/logging must continue to avoid recording message bodies.
- Before any child pilot, review provider terms, configure Zero Data Retention where available, complete legal/privacy review, and verify that the service is appropriate for the applicable jurisdictions.

## Existing product implementation boundaries

- Parent OTP delivery remains fail-closed until a real SMS provider is configured.
- Flutter child app currently contains an offline touch-based starter lesson, not a complete learning application.
- Parent and admin web applications are early functional foundations; end-to-end browser journeys are not fully verified.
- Parent/admin browser sessions are currently held in memory; refresh requires signing in again.
- Curriculum objective CRUD exists, but lesson/activity/story/game authoring and approval workflows are incomplete.
- Learning evidence APIs and review scheduling exist; trusted server-side activity evaluation and pilot-calibrated assessment remain.
- No complete end-to-end journey from parent onboarding through child learning to parent report has been verified.
- Data export/deletion, complete retention enforcement, edge rate limiting, administrator MFA, and full audit alerts are not complete.

## Platform and operations

- Android release artifact and iOS build have not yet been verified in the latest CI state.
- iOS release signing requires macOS/Xcode and Apple signing credentials.
- No staging or production deployment has been performed.
- Production infrastructure, domain/TLS, backups, monitoring, managed secrets/KMS and rollback automation are not configured.
- A successful Docker image build does not mean the service has been deployed or production-hardened.

## Product/privacy review

Before launch, obtain jurisdiction-specific legal and security review of child privacy obligations, consent, data retention, audio handling, parental rights, and third-party AI processing. Architecture controls do not replace legal advice.
