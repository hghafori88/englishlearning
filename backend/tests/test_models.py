from collections.abc import Iterator
from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.app.db.base import Base
from backend.app.models import Child, ConsentRecord, OtpChallenge, Parent, ParentSession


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

def test_otp_challenge_stores_verifier_and_has_expiry(db_session: Session) -> None:
    challenge = OtpChallenge(
        phone_lookup_hash="d" * 64,
        code_verifier_hash="e" * 64,
        expires_at=datetime.now(timezone.utc) + timedelta(minutes=5),
    )
    db_session.add(challenge)
    db_session.commit()

    assert challenge.id is not None
    assert challenge.code_verifier_hash == "e" * 64
    assert challenge.consumed_at is None
    assert challenge.failed_attempts == 0


def test_parent_session_stores_token_digest_and_can_be_revoked(db_session: Session) -> None:
    parent = Parent(phone_lookup_hash="f" * 64, phone_ciphertext="ciphertext")
    session_record = ParentSession(
        parent=parent,
        token_lookup_hash="1" * 64,
        expires_at=datetime.now(timezone.utc) + timedelta(days=14),
    )
    db_session.add(session_record)
    db_session.commit()

    assert session_record.parent_id == parent.id
    assert session_record.revoked_at is None
    session_record.revoked_at = datetime.now(timezone.utc)
    db_session.commit()
    assert session_record.revoked_at is not None


def test_otp_challenge_rejects_more_than_five_failed_attempts(db_session: Session) -> None:
    db_session.add(
        OtpChallenge(
            phone_lookup_hash="2" * 64,
            code_verifier_hash="3" * 64,
            expires_at=datetime.now(timezone.utc) + timedelta(minutes=5),
            failed_attempts=6,
        )
    )
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()
