from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    String,
    UniqueConstraint,
    func,
    true,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import Uuid

from backend.app.db.base import Base

if TYPE_CHECKING:
    from backend.app.models.consent import ConsentRecord
    from backend.app.models.parent import Parent


class Child(Base):
    __tablename__ = "children"
    __table_args__ = (
        CheckConstraint(
            "age_band IN ('3-5', '6-8', '9-12')",
            name="ck_children_supported_age_band",
        ),
        UniqueConstraint("id", "parent_id", name="uq_children_id_parent"),
        Index("ix_children_parent_active", "parent_id", "is_active"),
    )

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    parent_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("parents.id", ondelete="CASCADE"),
        nullable=False,
    )
    display_name: Mapped[str] = mapped_column(String(80), nullable=False)
    age_band: Mapped[str] = mapped_column(String(8), nullable=False, default="6-8")
    learning_locale: Mapped[str] = mapped_column(String(16), nullable=False, default="en")
    interface_locale: Mapped[str] = mapped_column(String(16), nullable=False, default="fa-IR")
    is_active: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=True, server_default=true()
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    parent: Mapped[Parent] = relationship(back_populates="children")
    consents: Mapped[list[ConsentRecord]] = relationship(
        back_populates="child",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    def __repr__(self) -> str:
        return (
            f"Child(id={self.id!r}, parent_id={self.parent_id!r}, "
            f"age_band={self.age_band!r})"
        )
