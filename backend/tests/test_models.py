from collections.abc import Iterator

import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.app.db.base import Base
from backend.app.models import Child, ConsentRecord, Parent


@pytest.fixture
def db_session() -> Iterator[Session]:
    engine = create_engine("sqlite+pysqlite:///:memory:")

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(dbapi_connection, _connection_record) -> None:
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(engine)
    try:
        with Session(engine) as session:
            yield session
    finally:
        engine.dispose()


def test_parent_can_own_multiple_children_and_record_consent(db_session: Session) -> None:
    parent = Parent(phone_lookup_hash="a" * 64, phone_ciphertext="encrypted-value")
    parent.children.extend(
        [
            Child(display_name="Learner A", age_band="6-8"),
            Child(display_name="Learner B", age_band="6-8"),
        ]
    )
    db_session.add(parent)
    db_session.flush()

    child = parent.children[0]
    db_session.add(
        ConsentRecord(
            child_id=child.id,
            parent_id=parent.id,
            purpose="voice_processing",
            policy_version="1.0",
            granted=True,
        )
    )
    db_session.commit()

    assert len(parent.children) == 2
    assert parent.children[0].consents[0].purpose == "voice_processing"


def test_consent_cannot_be_recorded_by_a_different_parent(db_session: Session) -> None:
    parent_a = Parent(phone_lookup_hash="a" * 64, phone_ciphertext="encrypted-a")
    parent_b = Parent(phone_lookup_hash="b" * 64, phone_ciphertext="encrypted-b")
    child = Child(parent=parent_a, display_name="Learner", age_band="6-8")
    db_session.add_all([parent_a, parent_b])
    db_session.flush()

    db_session.add(
        ConsentRecord(
            child_id=child.id,
            parent_id=parent_b.id,
            purpose="personalization",
            policy_version="1.0",
            granted=True,
        )
    )
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()


def test_phone_lookup_hash_must_be_unique(db_session: Session) -> None:
    db_session.add_all(
        [
            Parent(phone_lookup_hash="c" * 64, phone_ciphertext="encrypted-a"),
            Parent(phone_lookup_hash="c" * 64, phone_ciphertext="encrypted-b"),
        ]
    )
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()
