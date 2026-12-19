from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    Index,
    Integer,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Uuid

from backend.app.db.base import Base


class LearningProgress(Base):
    __tablename__ = "learning_progress"
    __table_args__ = (
        ForeignKeyConstraint(
            ["child_id", "parent_id"],
            ["children.id", "children.parent_id"],
            ondelete="CASCADE",
            name="fk_learning_progress_child_parent",
        ),
        ForeignKeyConstraint(
            ["objective_id"],
            ["learning_objectives.id"],
            ondelete="RESTRICT",
            name="fk_learning_progress_objective",
        ),
        UniqueConstraint("child_id", "objective_id", name="uq_learning_progress_child_objective"),
        CheckConstraint(
            "status IN ('not_started', 'in_progress', 'mastered')",
            name="ck_learning_progress_status",
        ),
        CheckConstraint(
            "presentation_count >= 0 AND completion_count >= 0 "
            "AND correct_attempt_count >= 0 AND incorrect_attempt_count >= 0 "
            "AND repeated_success_count >= 0 AND delayed_recall_pass_count >= 0 "
            "AND transfer_pass_count >= 0 AND successful_review_streak >= 0 "
            "AND review_interval_days >= 0",
            name="ck_learning_progress_nonnegative_counts",
        ),
        Index("ix_learning_progress_parent_next_review", "parent_id", "next_review_at"),
    )

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    child_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), nullable=False)
    parent_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), nullable=False)
    objective_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("learning_objectives.id", ondelete="RESTRICT"),
        nullable=False,
    )
    status: Mapped[str] = mapped_column(String(16), nullable=False, default="not_started")
    presentation_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    completion_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    correct_attempt_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    incorrect_attempt_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    repeated_success_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    delayed_recall_pass_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    transfer_pass_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    successful_review_streak: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    review_interval_days: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    last_evidence_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    next_review_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    mastered_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )
