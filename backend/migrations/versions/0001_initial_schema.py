"""Create parent, child, and consent tables.

Revision ID: 0001_initial_schema
Revises:
Create Date: 2026-12-20
"""

from alembic import op
import sqlalchemy as sa

revision = "0001_initial_schema"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "parents",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("phone_lookup_hash", sa.String(length=64), nullable=False),
        sa.Column("phone_ciphertext", sa.Text(), nullable=False),
        sa.Column("is_active", sa.Boolean(), server_default=sa.true(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name="pk_parents"),
        sa.UniqueConstraint("phone_lookup_hash", name="uq_parents_phone_lookup_hash"),
    )

    op.create_table(
        "children",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("parent_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("display_name", sa.String(length=80), nullable=False),
        sa.Column("age_band", sa.String(length=8), nullable=False),
        sa.Column("learning_locale", sa.String(length=16), nullable=False),
        sa.Column("interface_locale", sa.String(length=16), nullable=False),
        sa.Column("is_active", sa.Boolean(), server_default=sa.true(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.CheckConstraint(
            "age_band IN ('3-5', '6-8', '9-12')",
            name="ck_children_supported_age_band",
        ),
        sa.ForeignKeyConstraint(["parent_id"], ["parents.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id", name="pk_children"),
        sa.UniqueConstraint("id", "parent_id", name="uq_children_id_parent"),
    )
    op.create_index("ix_children_parent_active", "children", ["parent_id", "is_active"])

    op.create_table(
        "consent_records",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("child_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("parent_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("purpose", sa.String(length=32), nullable=False),
        sa.Column("policy_version", sa.String(length=32), nullable=False),
        sa.Column("granted", sa.Boolean(), nullable=False),
        sa.Column(
            "recorded_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.CheckConstraint(
            "purpose IN ('account', 'personalization', 'voice_processing', 'analytics')",
            name="ck_consent_records_supported_purpose",
        ),
        sa.ForeignKeyConstraint(
            ["child_id", "parent_id"],
            ["children.id", "children.parent_id"],
            ondelete="CASCADE",
            name="fk_consent_child_parent",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_consent_records"),
    )
    op.create_index(
        "ix_consent_child_purpose_recorded",
        "consent_records",
        ["child_id", "purpose", "recorded_at"],
    )


def downgrade() -> None:
    op.drop_index("ix_consent_child_purpose_recorded", table_name="consent_records")
    op.drop_table("consent_records")
    op.drop_index("ix_children_parent_active", table_name="children")
    op.drop_table("children")
    op.drop_table("parents")
