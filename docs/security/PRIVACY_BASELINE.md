# Security and Child Privacy Baseline

## Non-negotiable principles

- Parent-controlled account and child profile access.
- Explicit parent consent before collecting child personal data or processing recordings.
- Data minimization and purpose limitation.
- No public child profiles, direct messaging, or social discovery in MVP.
- No child-targeted advertising.
- No logging of passwords, OTP codes, access tokens, raw audio, or unnecessary child identifiers.
- TLS in transit and encryption at rest for production data and backups.
- Short retention for raw audio; prefer derived learning evidence when sufficient.
- Parent-accessible data review and deletion workflows.
- Administrative access separated from parent access and audited.

## Access control

Every child-scoped query must be constrained by the authenticated parent's ownership. A child ID supplied by the client is a selector, not proof of authorization. Add negative tests proving that one parent cannot read, change, or delete another parent's child data.

## Authentication

The MVP uses parent OTP login. OTP codes must be short-lived, single-use, rate-limited, and stored as a secure verifier rather than plaintext. Do not expose a production bypass or log codes. A local development adapter may be used only when explicitly configured for non-production.

## Legal review

Assess applicable requirements by actual launch market, including COPPA where relevant in the United States and GDPR/children's data requirements where relevant in the EEA. Product engineering controls do not replace jurisdiction-specific legal advice or launch privacy review.
