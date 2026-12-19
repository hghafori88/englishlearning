# Parent Web Application

Lightweight responsive RTL web client for parents. This initial increment uses browser-native modules and CSS without a frontend framework or runtime package dependencies.

## Implemented flows

- Parent OTP request and verification.
- In-memory bearer session (not written to localStorage or cookies).
- Child profile list, create, read/report access, and soft deactivation.
- Consent history creation for account processing, personalization, and voice processing.
- Learning evidence summary and due-review view.
- User-facing error when SMS provider is missing; the app does not claim that a code was sent.

## Local development

1. Start the backend and PostgreSQL using the repository's Docker Compose or Python instructions.
2. Apply migrations: `alembic upgrade head`.
3. Seed starter objectives: `python scripts/seed_curriculum.py`.
4. Serve this directory from the repository root with a local static server, for example:

   ```bash
   python -m http.server 4173 --directory apps/parent-web
   ```

5. Open `http://localhost:4173`. The API base defaults to `http://localhost:8000/api/v1` and is set on the root HTML element's `data-api-base` attribute.
6. Parent OTP login remains unavailable until a real SMS delivery adapter and the required auth secrets are configured.

## Tests

From this directory:

```bash
npm test
npm run check
```

Tests use Node's built-in test runner and do not require npm dependencies.

## Scope limits

- No password/OTP bypass exists.
- Session token is in-memory only; refreshing the page logs the parent out.
- No refresh-token rotation or secure HttpOnly cookie session is implemented.
- No admin interface, account recovery, full data export, or hard-deletion workflow is included yet.
- Reports display evidence counters, not a standardized language-proficiency score.
