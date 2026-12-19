from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    Index,
    Integer,
    String,
    Text,
    func,
    true,
)
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Uuid

from backend.app.db.base import Base


class LearningObjective(Base):
    __tablename__ = "learning_objectives"
    __table_args__ = (
        CheckConstraint(
            "skill IN ('vocabulary', 'listening', 'speaking', 'phonics', "
            "'sentence_building', 'reading')",
            name="ck_learning_objectives_skill",
        ),
        CheckConstraint("sequence_order >= 0", name="ck_learning_objectives_sequence"),
        Index("ix_learning_objectives_active_sequence", "is_active", "sequence_order"),
    )

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    code: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    title: Mapped[str] = mapped_column(String(160), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    skill: Mapped[str] = mapped_column(String(32), nullable=False)
    age_band: Mapped[str] = mapped_column(String(8), nullable=False, default="6-8")
    level: Mapped[str] = mapped_column(String(16), nullable=False, default="pre_a1")
    sequence_order: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    is_active: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=True, server_default=true()
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
