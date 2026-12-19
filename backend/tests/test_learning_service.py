from datetime import UTC, datetime, timedelta
from decimal import Decimal
from uuid import uuid4

import pytest
import pytest_asyncio
from sqlalchemy import event, select
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from backend.app.db.base import Base
from backend.app.learning.service import LearningDomainError, record_learning_evidence
from backend.app.models import (
    Child,
    LearningEvidence,
    LearningObjective,
    LearningProgress,
    Parent,
)


@pytest_asyncio.fixture
async def learning_context():
    engine = create_async_engine("sqlite+aiosqlite:///:memory:")

    @event.listens_for(engine.sync_engine, "connect")
    def enable_foreign_keys(dbapi_connection, _connection_record) -> None:
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(engine, expire_on_commit=False)

    async with factory() as session:
        parent = Parent(phone_lookup_hash="p" * 64, phone_ciphertext="ciphertext")
        child = Child(parent=parent, display_name="Learner", age_band="6-8")
        objective = LearningObjective(
            code="VOC-TEST-001",
            title="Test vocabulary",
            description="Recognize a small set of familiar words.",
            skill="vocabulary",
            age_band="6-8",
            level="pre_a1",
            sequence_order=1,
        )
        session.add_all([parent, child, objective])
        await session.commit()
        data = {"parent_id": parent.id, "child_id": child.id, "objective_id": objective.id}

    yield factory, data
    await engine.dispose()


@pytest.mark.asyncio
async def test_completion_and_single_correct_answer_do_not_mean_mastery(learning_context) -> None:
    factory, ids = learning_context
    async with factory() as session:
        await record_learning_evidence(
            session,
            **ids,
            evidence_type="presented",
        )
        await record_learning_evidence(
            session,
            **ids,
            evidence_type="completed",
        )
        progress = await record_learning_evidence(
            session,
            **ids,
            evidence_type="response_correct",
            score=Decimal("1.0"),
        )

        assert progress.status == "in_progress"
        assert progress.presentation_count == 1
        assert progress.completion_count == 1
        assert progress.correct_attempt_count == 1
        assert progress.repeated_success_count == 0
        assert progress.mastered_at is None


@pytest.mark.asyncio
async def test_mastery_requires_repeated_success_delayed_recall_and_transfer(
    learning_context,
) -> None:
    factory, ids = learning_context
    event_time = datetime(2026, 1, 1, tzinfo=UTC)

    async with factory() as session:
        progress = None
        intervals = []
        for offset in range(3):
            progress = await record_learning_evidence(
                session,
                **ids,
                evidence_type="repeated_success",
                occurred_at=event_time + timedelta(days=offset),
            )
            intervals.append(progress.review_interval_days)

        assert intervals == [1, 3, 7]
        assert progress.status == "in_progress"

        progress = await record_learning_evidence(
            session,
            **ids,
            evidence_type="delayed_recall_pass",
            occurred_at=event_time + timedelta(days=10),
        )
        assert progress.status == "in_progress"
        assert progress.review_interval_days == 14

        progress = await record_learning_evidence(
            session,
            **ids,
            evidence_type="transfer_pass",
            occurred_at=event_time + timedelta(days=24),
        )
        assert progress.status == "mastered"
        assert progress.repeated_success_count == 3
        assert progress.delayed_recall_pass_count == 1
        assert progress.transfer_pass_count == 1
        assert progress.review_interval_days == 30
        assert progress.mastered_at is not None


@pytest.mark.asyncio
async def test_incorrect_response_resets_review_streak(learning_context) -> None:
    factory, ids = learning_context
    event_time = datetime(2026, 2, 1, tzinfo=UTC)

    async with factory() as session:
        await record_learning_evidence(
            session,
            **ids,
            evidence_type="repeated_success",
            occurred_at=event_time,
        )
        progress = await record_learning_evidence(
            session,
            **ids,
            evidence_type="response_incorrect",
            occurred_at=event_time + timedelta(days=1),
        )

        assert progress.incorrect_attempt_count == 1
        assert progress.successful_review_streak == 0
        assert progress.review_interval_days == 1
        assert progress.next_review_at is not None


@pytest.mark.asyncio
async def test_learning_evidence_is_scoped_to_child_owner(learning_context) -> None:
    factory, ids = learning_context
    async with factory() as session:
        with pytest.raises(LearningDomainError):
            await record_learning_evidence(
                session,
                child_id=ids["child_id"],
                parent_id=uuid4(),
                objective_id=ids["objective_id"],
                evidence_type="presented",
            )


@pytest.mark.asyncio
async def test_learning_score_must_be_between_zero_and_one(learning_context) -> None:
    factory, ids = learning_context
    async with factory() as session:
        with pytest.raises(LearningDomainError):
            await record_learning_evidence(
                session,
                **ids,
                evidence_type="response_correct",
                score=Decimal("1.2"),
            )

        evidence = await session.scalars(select(LearningEvidence))
        assert list(evidence) == []
        progress = await session.scalars(select(LearningProgress))
        assert list(progress) == []
