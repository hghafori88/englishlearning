from datetime import UTC, datetime
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.auth.dependencies import get_current_parent_id
from backend.app.db.session import get_db_session
from backend.app.models import Child, LearningObjective, LearningProgress

router = APIRouter(tags=["learning"])
ParentIdDep = Annotated[UUID, Depends(get_current_parent_id)]
DbSessionDep = Annotated[AsyncSession, Depends(get_db_session)]


class ObjectiveResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    code: str
    title: str
    description: str
    skill: str
    age_band: str
    level: str
    sequence_order: int


class LearningProgressResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    objective_id: UUID
    status: str
    presentation_count: int
    completion_count: int
    correct_attempt_count: int
    incorrect_attempt_count: int
    repeated_success_count: int
    delayed_recall_pass_count: int
    transfer_pass_count: int
    review_interval_days: int
    last_evidence_at: datetime | None
    next_review_at: datetime | None
    mastered_at: datetime | None


async def assert_owned_active_child(
    session: AsyncSession,
    parent_id: UUID,
    child_id: UUID,
) -> None:
    result = await session.execute(
        select(Child.id).where(
            Child.id == child_id,
            Child.parent_id == parent_id,
            Child.is_active.is_(True),
        )
    )
    if result.scalar_one_or_none() is None:
        raise HTTPException(status_code=404, detail="Child profile not found.")


@router.get("/curriculum/objectives", response_model=list[ObjectiveResponse])
async def list_curriculum_objectives(
    parent_id: ParentIdDep,
    session: DbSessionDep,
) -> list[LearningObjective]:
    del parent_id
    result = await session.scalars(
        select(LearningObjective)
        .where(LearningObjective.is_active.is_(True), LearningObjective.age_band == "6-8")
        .order_by(LearningObjective.sequence_order.asc())
    )
    return list(result)


@router.get(
    "/children/{child_id}/learning/progress",
    response_model=list[LearningProgressResponse],
)
async def read_learning_progress(
    child_id: UUID,
    parent_id: ParentIdDep,
    session: DbSessionDep,
) -> list[LearningProgress]:
    await assert_owned_active_child(session, parent_id, child_id)
    result = await session.scalars(
        select(LearningProgress)
        .where(
            LearningProgress.child_id == child_id,
            LearningProgress.parent_id == parent_id,
        )
        .order_by(LearningProgress.updated_at.desc())
    )
    return list(result)


@router.get(
    "/children/{child_id}/learning/review",
    response_model=list[LearningProgressResponse],
)
async def read_due_reviews(
    child_id: UUID,
    parent_id: ParentIdDep,
    session: DbSessionDep,
) -> list[LearningProgress]:
    await assert_owned_active_child(session, parent_id, child_id)
    now = datetime.now(UTC)
    result = await session.scalars(
        select(LearningProgress)
        .where(
            LearningProgress.child_id == child_id,
            LearningProgress.parent_id == parent_id,
            LearningProgress.status != "mastered",
            LearningProgress.next_review_at.is_not(None),
            LearningProgress.next_review_at <= now,
        )
        .order_by(LearningProgress.next_review_at.asc())
    )
    return list(result)
