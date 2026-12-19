"""Add OTP challenge and parent session persistence.

Revision ID: 0002_auth_primitives
Revises: 0001_initial_schema
Create Date: 2026-12-20
"""

import sqlalchemy as sa
from alembic import op

revision = "0002_auth_primitives"
down_revision = "0001_initial_schema"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "otp_challenges",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("phone_lookup_hash", sa.String(length=64), nullable=False),
        sa.Column("code_verifier_hash", sa.String(length=64), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("consumed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("failed_attempts", sa.Integer(), server_default=sa.text("0"), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.CheckConstraint(
            "failed_attempts >= 0 AND failed_attempts <= 5",
            name="ck_otp_challenges_failed_attempts",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_otp_challenges"),
    )
    op.create_index(
        "ix_otp_phone_created",
        "otp_challenges",
        ["phone_lookup_hash", "created_at"],
    )

    op.create_table(
        "parent_sessions",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("parent_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("token_lookup_hash", sa.String(length=64), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("revoked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("last_seen_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(["parent_id"], ["parents.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id", name="pk_parent_sessions"),
        sa.UniqueConstraint("token_lookup_hash", name="uq_parent_sessions_token_lookup_hash"),
    )
    op.create_index(
        "ix_parent_sessions_parent_expiry",
        "parent_sessions",
        ["parent_id", "expires_at"],
    )


def downgrade() -> None:
    op.drop_index("ix_parent_sessions_parent_expiry", table_name="parent_sessions")
    op.drop_table("parent_sessions")
    op.drop_index("ix_otp_phone_created", table_name="otp_challenges")
    op.drop_table("otp_challenges")
