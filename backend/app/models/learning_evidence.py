from datetime import datetime
from decimal import Decimal
from uuid import UUID, uuid4

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    Index,
    Numeric,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Uuid

from backend.app.db.base import Base


class LearningEvidence(Base):
    __tablename__ = "learning_evidence"
    __table_args__ = (
        ForeignKeyConstraint(
            ["child_id", "parent_id"],
            ["children.id", "children.parent_id"],
            ondelete="CASCADE",
            name="fk_learning_evidence_child_parent",
        ),
        ForeignKeyConstraint(
            ["objective_id"],
            ["learning_objectives.id"],
            ondelete="RESTRICT",
            name="fk_learning_evidence_objective",
        ),
        CheckConstraint(
            "evidence_type IN ('presented', 'completed', 'response_correct', "
            "'response_incorrect', 'repeated_success', 'delayed_recall_pass', "
            "'delayed_recall_fail', 'transfer_pass', 'transfer_fail')",
            name="ck_learning_evidence_type",
        ),
        CheckConstraint(
            "score IS NULL OR (score >= 0 AND score <= 1)",
            name="ck_learning_evidence_score",
        ),
        Index("ix_learning_evidence_child_objective_time", "child_id", "objective_id", "occurred_at"),
    )

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    child_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), nullable=False)
    parent_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), nullable=False)
    objective_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("learning_objectives.id", ondelete="RESTRICT"),
        nullable=False,
    )
    evidence_type: Mapped[str] = mapped_column(String(32), nullable=False)
    score: Mapped[Decimal | None] = mapped_column(Numeric(5, 4))
    activity_ref: Mapped[str | None] = mapped_column(String(80))
    occurred_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
