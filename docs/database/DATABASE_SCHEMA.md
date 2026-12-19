# Database Schema — Initial Version

**Migration:** `0001_initial_schema`  
**Status:** ORM models and initial Alembic migration added; PostgreSQL execution is pending CI.

## Tables

### parents

Stores parent account identity.

- `id`: UUID primary key.
- `phone_lookup_hash`: unique 64-character keyed lookup digest; the raw phone number must not be stored in this column.
- `phone_ciphertext`: encrypted phone number payload; application-level encryption/key management is not implemented yet.
- `is_active`, `created_at`, `updated_at`.

### children

Stores a child profile owned by exactly one parent.

- `id`: UUID primary key.
- `parent_id`: foreign key to `parents.id`, cascading on parent deletion.
- `display_name`: short in-app display label; encourage a nickname rather than a full legal name.
- `age_band`: constrained to `3-5`, `6-8`, or `9-12`; launch MVP uses `6-8`.
- `learning_locale`: defaults to `en`.
- `interface_locale`: defaults to `fa-IR`.
- `is_active`, `created_at`, `updated_at`.

A composite unique key over `(id, parent_id)` supports ownership-constrained references.

### consent_records

Append-style history of parent consent decisions.

- `id`: UUID primary key.
- `child_id` and `parent_id`: composite foreign key to the same child/owner pair, preventing a different parent from registering consent for that child.
- `purpose`: constrained to account, personalization, voice processing, or analytics.
- `policy_version`: the consent text/policy version shown to the parent.
- `granted`: whether consent was granted at that time.
- `recorded_at`: server timestamp.

## Integrity and privacy design

- Ownership is enforced in the relational schema for consent records and must also be enforced in every application query.
- No child's date of birth or legal identity is required by this initial schema.
- The model expects the phone number to be encrypted and queried through a keyed digest. Encryption and HMAC key management must be implemented using a managed secret/KMS strategy before real parent accounts are stored.
- Consent history and account/child deletion retention behavior require a jurisdiction-specific policy before production.
- The current cascade behavior is for development and must be reconciled with legally required audit retention and deletion policies.

## Migration commands

After setting `DATABASE_URL`:

```bash
alembic upgrade head
alembic current
alembic downgrade -1
```

Generate a future migration with:

```bash
alembic revision --autogenerate -m "describe change"
```

Always inspect generated migration code before applying it. Production migrations must be backed up and run as a controlled release step.
