# Deployment Status

**Status:** NOT DEPLOYED

## Current state

- Local API Dockerfile: added, not built in this environment.
- Local PostgreSQL + API Docker Compose: added, not started in this environment.
- Backend GitHub Actions workflow: added, execution pending.
- Staging environment: not configured.
- Production environment: not configured.
- DNS/TLS: not configured.
- Backups and monitoring: documentation and implementation pending.

## Required before deployment

1. Provision target infrastructure and restrict network access.
2. Create production secrets in the hosting platform's secret manager.
3. Configure managed PostgreSQL or hardened PostgreSQL with encrypted backups.
4. Configure TLS, domain, reverse proxy, firewall, and health monitoring.
5. Run migrations in a controlled release step.
6. Verify restore and rollback procedures.
7. Complete child privacy and security review.
8. Obtain explicit deployment authorization before any production deployment.

No production deployment has been attempted.
