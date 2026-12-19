from datetime import UTC, datetime, timedelta
from uuid import uuid4

import httpx
import pytest
import pytest_asyncio
from cryptography.fernet import Fernet
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from backend.app.auth.crypto import encrypt_phone, phone_lookup_digest, session_token_digest
from backend.app.core.config import Settings
from backend.app.db.base import Base
from backend.app.db.session import get_db_session
from backend.app.main import app
from backend.app.models import Child, Parent, ParentSession
from backend.app.core.config import get_settings


@pytest_asyncio.fixture
async def parent_api_context():
    engine = create_async_engine("sqlite+aiosqlite:///:memory:")
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(engine, expire_on_commit=False)

    settings = Settings(
        phone_lookup_hmac_key="l" * 32,
        phone_encryption_key=Fernet.generate_key().decode("ascii"),
        otp_hash_pepper="o" * 32,
        session_hash_pepper="s" * 32,
    )
    token = "parent-a-session-token"
    second_token = "parent-b-session-token"

    async with factory() as session:
        parent_a = Parent(
            phone_lookup_hash=phone_lookup_digest("+491701234567", settings.phone_lookup_hmac_key),
            phone_ciphertext=encrypt_phone("+491701234567", settings.phone_encryption_key),
        )
        parent_b = Parent(
            phone_lookup_hash=phone_lookup_digest("+491701234568", settings.phone_lookup_hmac_key),
            phone_ciphertext=encrypt_phone("+491701234568", settings.phone_encryption_key),
        )
        session.add_all([parent_a, parent_b])
        await session.flush()

        child_a = Child(parent_id=parent_a.id, display_name="Learner A", age_band="6-8")
        child_b = Child(parent_id=parent_b.id, display_name="Learner B", age_band="6-8")
        session.add_all([child_a, child_b])
        await session.flush()

        session.add_all(
            [
                ParentSession(
                    parent_id=parent_a.id,
                    token_lookup_hash=session_token_digest(token, settings.session_hash_pepper),
                    expires_at=datetime.now(UTC) + timedelta(days=10),
                ),
                ParentSession(
                    parent_id=parent_b.id,
                    token_lookup_hash=session_token_digest(
                        second_token,
                        settings.session_hash_pepper,
                    ),
                    expires_at=datetime.now(UTC) + timedelta(days=10),
                ),
            ]
        )
        await session.commit()
        child_a_id = child_a.id
        child_b_id = child_b.id

    async def override_db_session():
        async with factory() as session:
            yield session

    app.dependency_overrides[get_db_session] = override_db_session
    app.dependency_overrides[get_settings] = lambda: settings

    yield {
        "factory": factory,
        "token": token,
        "second_token": second_token,
        "child_a_id": child_a_id,
        "child_b_id": child_b_id,
    }

    app.dependency_overrides.clear()
    await engine.dispose()


@pytest.mark.asyncio
async def test_child_api_enforces_parent_ownership_and_consent(parent_api_context) -> None:
    token = parent_api_context["token"]
    child_a_id = parent_api_context["child_a_id"]
    child_b_id = parent_api_context["child_b_id"]

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        unauthenticated = await client.get("/api/v1/children")
        assert unauthenticated.status_code in {401, 403}

        headers = {"Authorization": f"Bearer {token}"}
        children = await client.get("/api/v1/children", headers=headers)
        assert children.status_code == 200
        assert [row["display_name"] for row in children.json()] == ["Learner A"]

        own_child = await client.get(f"/api/v1/children/{child_a_id}", headers=headers)
        assert own_child.status_code == 200

        other_child = await client.get(f"/api/v1/children/{child_b_id}", headers=headers)
        assert other_child.status_code == 404

        cross_parent_update = await client.patch(
            f"/api/v1/children/{child_b_id}",
            headers=headers,
            json={"display_name": "Stolen profile"},
        )
        assert cross_parent_update.status_code == 404

        created = await client.post(
            "/api/v1/children",
            headers=headers,
            json={"display_name": "New learner"},
        )
        assert created.status_code == 201
        created_id = created.json()["id"]

        consent = await client.post(
            f"/api/v1/children/{created_id}/consents",
            headers=headers,
            json={
                "purpose": "voice_processing",
                "policy_version": "1.0",
                "granted": True,
            },
        )
        assert consent.status_code == 201
        assert consent.json()["parent_id"] is not None

        history = await client.get(
            f"/api/v1/children/{created_id}/consents",
            headers=headers,
        )
        assert history.status_code == 200
        assert len(history.json()) == 1

        deactivated = await client.delete(
            f"/api/v1/children/{created_id}",
            headers=headers,
        )
        assert deactivated.status_code == 204

        hidden_after_deactivation = await client.get(
            f"/api/v1/children/{created_id}",
            headers=headers,
        )
        assert hidden_after_deactivation.status_code == 404


@pytest.mark.asyncio
async def test_second_parent_cannot_read_first_parents_child(parent_api_context) -> None:
    headers = {"Authorization": f"Bearer {parent_api_context['second_token']}"}
    child_a_id = parent_api_context["child_a_id"]

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.get(
            f"/api/v1/children/{child_a_id}",
            headers=headers,
        )

    assert response.status_code == 404
