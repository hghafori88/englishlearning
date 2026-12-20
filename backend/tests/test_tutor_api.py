from datetime import UTC, datetime, timedelta

import httpx
import pytest
import pytest_asyncio
from cryptography.fernet import Fernet
from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from backend.app.ai.contracts import LLMRequest, LLMResult, UsageMetrics
from backend.app.ai.dependencies import get_ai_gateway
from backend.app.ai.gateway import AIGateway
from backend.app.auth.crypto import encrypt_phone, phone_lookup_digest, session_token_digest
from backend.app.core.config import Settings, get_settings
from backend.app.db.base import Base
from backend.app.db.session import get_db_session
from backend.app.main import app
from backend.app.models import Child, ConsentRecord, Parent, ParentSession


class CapturingLLMProvider:
    def __init__(self) -> None:
        self.request: LLMRequest | None = None

    async def complete(self, request: LLMRequest) -> LLMResult:
        self.request = request
        return LLMResult(
            content="Hello! What colour is the sky?",
            usage=UsageMetrics(
                provider="groq",
                model="openai/gpt-oss-20b",
                input_units=50,
                output_units=10,
            ),
        )


@pytest_asyncio.fixture
async def tutor_api_context():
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
    token = "parent-tutor-session-token"
    provider = CapturingLLMProvider()
    gateway = AIGateway(llm_provider=provider)

    async with factory() as session:
        parent = Parent(
            phone_lookup_hash=phone_lookup_digest("+491701234567", settings.phone_lookup_hmac_key),
            phone_ciphertext=encrypt_phone("+491701234567", settings.phone_encryption_key),
        )
        session.add(parent)
        await session.flush()
        child = Child(parent_id=parent.id, display_name="Private Child Name", age_band="6-8")
        session.add(child)
        await session.flush()
        session.add(
            ParentSession(
                parent_id=parent.id,
                token_lookup_hash=session_token_digest(token, settings.session_hash_pepper),
                expires_at=datetime.now(UTC) + timedelta(days=5),
            )
        )
        await session.commit()
        child_id = child.id

    async def override_db_session():
        async with factory() as session:
            yield session

    app.dependency_overrides[get_db_session] = override_db_session
    app.dependency_overrides[get_settings] = lambda: settings
    app.dependency_overrides[get_ai_gateway] = lambda: gateway

    yield {"token": token, "child_id": child_id, "provider": provider, "factory": factory}

    app.dependency_overrides.clear()
    await engine.dispose()


@pytest.mark.asyncio
async def test_tutor_requires_explicit_parent_personalization_consent(tutor_api_context) -> None:
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.post(
            f"/api/v1/children/{tutor_api_context['child_id']}/ai/tutor",
            headers={"Authorization": f"Bearer {tutor_api_context['token']}"},
            json={"message": "Hello"},
        )

    assert response.status_code == 403
    assert tutor_api_context["provider"].request is None


@pytest.mark.asyncio
async def test_tutor_uses_groq_gateway_without_child_profile_identifiers(
    tutor_api_context,
) -> None:
    async with tutor_api_context["factory"]() as session:
        session.add(
            ConsentRecord(
                child_id=tutor_api_context["child_id"],
                parent_id=await session.scalar(
                    select(Child.parent_id).where(
                        Child.id == tutor_api_context["child_id"]
                    )
                ),
                purpose="personalization",
                policy_version="1.0",
                granted=True,
            )
        )
        await session.commit()

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.post(
            f"/api/v1/children/{tutor_api_context['child_id']}/ai/tutor",
            headers={"Authorization": f"Bearer {tutor_api_context['token']}"},
            json={"message": "Teach me a colour."},
        )

    assert response.status_code == 200
    assert response.json()["provider"] == "groq"
    assert response.json()["reply"].startswith("Hello!")
    request = tutor_api_context["provider"].request
    assert request is not None
    assert request.max_output_tokens == 128
    assert "Private Child Name" not in " ".join(message.content for message in request.messages)
