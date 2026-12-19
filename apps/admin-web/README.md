# Admin Web Application

A lightweight Persian RTL content-management interface for authorized curriculum editors.

## Implemented functionality

- Admin login through the dedicated admin authentication API.
- In-memory admin session with explicit logout.
- List, create, update-title, and archive curriculum learning objectives.
- No default admin credentials or browser-stored passwords.
- Content access is enforced by backend roles; hidden UI controls are not treated as authorization.

## Provision the first administrator

Run migrations first, then set the following environment variables in a trusted server/operations shell or secret manager:

- `ADMIN_BOOTSTRAP_USERNAME`
- `ADMIN_BOOTSTRAP_PASSWORD` (minimum 14 characters)
- `ADMIN_SESSION_HASH_PEPPER` (independent random secret, at least 32 characters)

Run:

```bash
python scripts/bootstrap_admin.py
```

The account is created as `super_admin`. The bootstrap command refuses to overwrite an existing username. Never place production secrets in repository files or terminal transcripts.

## Local development

Serve this directory using a static server:

```bash
python -m http.server 4180 --directory apps/admin-web
```

Open `http://localhost:4180`. The API base defaults to `http://localhost:8000/api/v1`.

## Tests

```bash
npm test
npm run check
```

No external frontend package is required.

## Limits

This first admin increment manages curriculum objectives only. It does not yet include account/user administration, lesson/activity/story/game authoring, content approval workflows, provider configuration, usage analytics, or monitoring. Provider credentials must remain in an external secret manager, not in this UI.
