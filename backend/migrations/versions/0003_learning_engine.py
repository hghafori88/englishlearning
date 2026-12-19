"""Create curriculum objectives and learning evidence tables.

Revision ID: 0003_learning_engine
Revises: 0002_auth_primitives
Create Date: 2026-12-20
"""

import sqlalchemy as sa
from alembic import op

revision = "0003_learning_engine"
down_revision = "0002_auth_primitives"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "learning_objectives",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("code", sa.String(length=64), nullable=False),
        sa.Column("title", sa.String(length=160), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("skill", sa.String(length=32), nullable=False),
        sa.Column("age_band", sa.String(length=8), nullable=False),
        sa.Column("level", sa.String(length=16), nullable=False),
        sa.Column("sequence_order", sa.Integer(), nullable=False),
        sa.Column("is_active", sa.Boolean(), server_default=sa.true(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.CheckConstraint(
            "skill IN ('vocabulary', 'listening', 'speaking', 'phonics', "
            "'sentence_building', 'reading')",
            name="ck_learning_objectives_skill",
        ),
        sa.CheckConstraint("sequence_order >= 0", name="ck_learning_objectives_sequence"),
        sa.PrimaryKeyConstraint("id", name="pk_learning_objectives"),
        sa.UniqueConstraint("code", name="uq_learning_objectives_code"),
    )
    op.create_index(
        "ix_learning_objectives_active_sequence",
        "learning_objectives",
        ["is_active", "sequence_order"],
    )

    op.create_table(
        "learning_progress",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("child_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("parent_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("objective_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column(
            "presentation_count",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),        sa.Column(
            "completion_count",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),        sa.Column(
            "correct_attempt_count",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),        sa.Column(
            "incorrect_attempt_count",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),        sa.Column(
            "repeated_success_count",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),        sa.Column(
            "delayed_recall_pass_count",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),        sa.Column(
            "transfer_pass_count",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),        sa.Column(
            "successful_review_streak",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),        sa.Column(
            "review_interval_days",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),        sa.Column("last_evidence_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("next_review_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("mastered_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.CheckConstraint(
            "status IN ('not_started', 'in_progress', 'mastered')",
            name="ck_learning_progress_status",
        ),
        sa.CheckConstraint(
            "presentation_count >= 0 AND completion_count >= 0 "
            "AND correct_attempt_count >= 0 AND incorrect_attempt_count >= 0 "
            "AND repeated_success_count >= 0 AND delayed_recall_pass_count >= 0 "
            "AND transfer_pass_count >= 0 AND successful_review_streak >= 0 "
            "AND review_interval_days >= 0",
            name="ck_learning_progress_nonnegative_counts",
        ),
        sa.ForeignKeyConstraint(
            ["child_id", "parent_id"],
            ["children.id", "children.parent_id"],
            ondelete="CASCADE",
            name="fk_learning_progress_child_parent",
        ),
        sa.ForeignKeyConstraint(
            ["objective_id"],
            ["learning_objectives.id"],
            ondelete="RESTRICT",
            name="fk_learning_progress_objective",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_learning_progress"),
        sa.UniqueConstraint(
            "child_id",
            "objective_id",
            name="uq_learning_progress_child_objective",
        ),
    )
    op.create_index(
        "ix_learning_progress_parent_next_review",
        "learning_progress",
        ["parent_id", "next_review_at"],
    )

    op.create_table(
        "learning_evidence",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("child_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("parent_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("objective_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("evidence_type", sa.String(length=32), nullable=False),
        sa.Column("score", sa.Numeric(5, 4), nullable=True),
        sa.Column("activity_ref", sa.String(length=80), nullable=True),
        sa.Column(
            "occurred_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.CheckConstraint(
            "evidence_type IN ('presented', 'completed', 'response_correct', "
            "'response_incorrect', 'repeated_success', 'delayed_recall_pass', "
            "'delayed_recall_fail', 'transfer_pass', 'transfer_fail')",
            name="ck_learning_evidence_type",
        ),
        sa.CheckConstraint(
            "score IS NULL OR (score >= 0 AND score <= 1)",
            name="ck_learning_evidence_score",
        ),
        sa.ForeignKeyConstraint(
            ["child_id", "parent_id"],
            ["children.id", "children.parent_id"],
            ondelete="CASCADE",
            name="fk_learning_evidence_child_parent",
        ),
        sa.ForeignKeyConstraint(
            ["objective_id"],
            ["learning_objectives.id"],
            ondelete="RESTRICT",
            name="fk_learning_evidence_objective",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_learning_evidence"),
    )
    op.create_index(
        "ix_learning_evidence_child_objective_time",
        "learning_evidence",
        ["child_id", "objective_id", "occurred_at"],
    )


def downgrade() -> None:
    op.drop_index("ix_learning_evidence_child_objective_time", table_name="learning_evidence")
    op.drop_table("learning_evidence")
    op.drop_index("ix_learning_progress_parent_next_review", table_name="learning_progress")
    op.drop_table("learning_progress")
    op.drop_index(
        "ix_learning_objectives_active_sequence",
        table_name="learning_objectives",
    )
    op.drop_table("learning_objectives")
