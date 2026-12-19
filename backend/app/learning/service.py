from datetime import UTC, datetime, timedelta
from decimal import Decimal
from typing import Literal
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models import Child, LearningEvidence, LearningObjective, LearningProgress

EvidenceType = Literal[
    "presented",
    "completed",
    "response_correct",
    "response_incorrect",
    "repeated_success",
    "delayed_recall_pass",
    "delayed_recall_fail",
    "transfer_pass",
    "transfer_fail",
]
_REVIEW_INTERVALS_DAYS = (1, 3, 7, 14, 30)


class LearningDomainError(RuntimeError):
    """Raised when a learning evidence event cannot be recorded."""


async def record_learning_evidence(
    session: AsyncSession,
    *,
    child_id: UUID,
    parent_id: UUID,
    objective_id: UUID,
    evidence_type: EvidenceType,
    score: Decimal | None = None,
    activity_ref: str | None = None,
    occurred_at: datetime | None = None,
) -> LearningProgress:
    """Record trusted assessment evidence and update derived objective progress.

    Call this service only from a server-side evaluator. Client submissions must not
    be allowed to self-assert delayed recall, transfer, or repeated-success evidence.
    """
    child_result = await session.execute(
        select(Child).where(
            Child.id == child_id,
            Child.parent_id == parent_id,
            Child.is_active.is_(True),
        )
    )
    if child_result.scalar_one_or_none() is None:
        raise LearningDomainError("The child profile is not accessible.")

    objective_result = await session.execute(
        select(LearningObjective).where(
            LearningObjective.id == objective_id,
            LearningObjective.is_active.is_(True),
        )
    )
    if objective_result.scalar_one_or_none() is None:
        raise LearningDomainError("The learning objective is unavailable.")

    if score is not None and (score < Decimal("0") or score > Decimal("1")):
        raise LearningDomainError("Evidence score must be between zero and one.")

    event_time = occurred_at or datetime.now(UTC)
    progress_result = await session.execute(
        select(LearningProgress)
        .where(
            LearningProgress.child_id == child_id,
            LearningProgress.parent_id == parent_id,
            LearningProgress.objective_id == objective_id,
        )
        .with_for_update()
    )
    progress = progress_result.scalar_one_or_none()
    if progress is None:
        progress = LearningProgress(
            child_id=child_id,
            parent_id=parent_id,
            objective_id=objective_id,
            status="not_started",
        )
        session.add(progress)
        await session.flush()

    session.add(
        LearningEvidence(
            child_id=child_id,
            parent_id=parent_id,
            objective_id=objective_id,
            evidence_type=evidence_type,
            score=score,
            activity_ref=activity_ref,
            occurred_at=event_time,
        )
    )

    if evidence_type == "presented":
        progress.presentation_count += 1
        if progress.status == "not_started":
            progress.status = "in_progress"
    elif evidence_type == "completed":
        progress.completion_count += 1
        if progress.status == "not_started":
            progress.status = "in_progress"
    elif evidence_type == "response_correct":
        progress.correct_attempt_count += 1
        if progress.status == "not_started":
            progress.status = "in_progress"
    elif evidence_type == "response_incorrect":
        progress.incorrect_attempt_count += 1
        progress.successful_review_streak = 0
        progress.review_interval_days = 1
        progress.next_review_at = event_time + timedelta(days=1)
        if progress.status == "not_started":
            progress.status = "in_progress"
    elif evidence_type == "repeated_success":
        progress.repeated_success_count += 1
        _schedule_next_review(progress, event_time)
    elif evidence_type == "delayed_recall_pass":
        progress.delayed_recall_pass_count += 1
        _schedule_next_review(progress, event_time)
    elif evidence_type == "transfer_pass":
        progress.transfer_pass_count += 1
        _schedule_next_review(progress, event_time)
    elif evidence_type in {"delayed_recall_fail", "transfer_fail"}:
        progress.successful_review_streak = 0
        progress.review_interval_days = 1
        progress.next_review_at = event_time + timedelta(days=1)
        if progress.status == "not_started":
            progress.status = "in_progress"

    progress.last_evidence_at = event_time
    if (
        progress.repeated_success_count >= 3
        and progress.delayed_recall_pass_count >= 1
        and progress.transfer_pass_count >= 1
    ):
        progress.status = "mastered"
        progress.mastered_at = progress.mastered_at or event_time

    await session.commit()
    await session.refresh(progress)
    return progress


def _schedule_next_review(progress: LearningProgress, event_time: datetime) -> None:
    progress.successful_review_streak += 1
    index = min(progress.successful_review_streak - 1, len(_REVIEW_INTERVALS_DAYS) - 1)
    interval = _REVIEW_INTERVALS_DAYS[index]
    progress.review_interval_days = interval
    progress.next_review_at = event_time + timedelta(days=interval)
    if progress.status == "not_started":
        progress.status = "in_progress"
