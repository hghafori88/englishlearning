from datetime import UTC
from datetime import datetime
from uuid import UUID

import pytest
import pytest_asyncio
from cryptography.fernet import Fernet
from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from backend.app.auth.service import (
    AuthService,
    InvalidOtp,
    OtpRateLimitExceeded,
)
from backend.app.core.config import Settings
from backend.app.db.base import Base
from backend.app.models import OtpChallenge, Parent, ParentSession


class CapturingOtpProvider:
    def __init__(self) -> None:
        self.sent: list[tuple[str, str]] = []

    async def send_code(self, *, phone_number: str, code: str) -> None:
        self.sent.append((phone_number, code))


@pytest_asyncio.fixture
async def session_factory() -> async_sessionmaker:
    engine = create_async_engine("sqlite+aiosqlite:///:memory:")
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(engine, expire_on_commit=False)
    yield factory
    await engine.dispose()


def make_settings() -> Settings:
    return Settings(
        phone_lookup_hmac_key="a" * 32,
        phone_encryption_key=Fernet.generate_key().decode("ascii"),
        otp_hash_pepper="b" * 32,
        session_hash_pepper="c" * 32,
    )


@pytest.mark.asyncio
async def test_otp_flow_creates_parent_and_revocable_session(session_factory) -> None:
    provider = CapturingOtpProvider()
    async with session_factory() as session:
        service = AuthService(
            session=session,
            settings=make_settings(),
            delivery_provider=provider,
        )
        request = await service.request_otp("+491701234567")
        assert request.challenge_id is not None
        assert provider.sent[0][0] == "+491701234567"
        code = provider.sent[0][1]

        result = await service.verify_otp("+491701234567", request.challenge_id, code)
        parent_id = result.parent_id
        assert isinstance(parent_id, UUID)
        assert await service.authenticate_session(result.access_token) == parent_id

        parent = await session.get(Parent, parent_id)
        assert parent is not None
        assert parent.phone_ciphertext != "+491701234567"

        sessions = await session.scalars(select(ParentSession))
        stored = list(sessions)
        assert len(stored) == 1
        assert stored[0].token_lookup_hash != result.access_token
        assert stored[0].revoked_at is None

        assert await service.revoke_session(result.access_token)
        assert await service.authenticate_session(result.access_token) is None


@pytest.mark.asyncio
async def test_otp_request_is_rate_limited_per_phone(session_factory) -> None:
    provider = CapturingOtpProvider()
    async with session_factory() as session:
        service = AuthService(
            session=session,
            settings=make_settings(),
            delivery_provider=provider,
        )
        await service.request_otp("+491701234567")
        await service.request_otp("+491701234567")
        await service.request_otp("+491701234567")

        with pytest.raises(OtpRateLimitExceeded):
            await service.request_otp("+491701234567")


@pytest.mark.asyncio
async def test_otp_is_one_time_and_wrong_attempts_are_bounded(session_factory) -> None:
    provider = CapturingOtpProvider()
    async with session_factory() as session:
        service = AuthService(
            session=session,
            settings=make_settings(),
            delivery_provider=provider,
        )
        request = await service.request_otp("+491701234567")
        for _ in range(5):
            with pytest.raises(InvalidOtp):
                await service.verify_otp(
                    "+491701234567",
                    request.challenge_id,
                    "000000",
                )

        with pytest.raises(InvalidOtp):
            await service.verify_otp(
                "+491701234567",
                request.challenge_id,
                provider.sent[0][1],
            )
