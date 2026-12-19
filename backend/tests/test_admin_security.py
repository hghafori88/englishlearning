from datetime import UTC, datetime, timedelta

import pytest
import pytest_asyncio
from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from backend.app.admin.security import (
    AdminAuthService,
    InvalidAdminCredentials,
    hash_admin_password,
)
from backend.app.core.config import Settings
from backend.app.db.base import Base
from backend.app.models import AdminSession, AdminUser


@pytest_asyncio.fixture
async def admin_session_factory():
    engine = create_async_engine("sqlite+aiosqlite:///:memory:")
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(engine, expire_on_commit=False)
    yield factory
    await engine.dispose()


def make_settings() -> Settings:
    return Settings(admin_session_hash_pepper="a" * 32)


@pytest.mark.asyncio
async def test_admin_login_creates_hashed_revocable_session(admin_session_factory) -> None:
    password = "safe-long-passphrase-2026!"
    async with admin_session_factory() as session:
        user = AdminUser(
            username="content.editor",
            password_hash=hash_admin_password(password),
            role="content_admin",
        )
        session.add(user)
        await session.commit()

        service = AdminAuthService(session=session, settings=make_settings())
        logged_in = await service.login("CONTENT.EDITOR", password)

        assert logged_in.username == "content.editor"
        assert logged_in.role == "content_admin"
        assert await service.authenticate(logged_in.access_token) is not None

        stored_sessions = await session.scalars(select(AdminSession))
        records = list(stored_sessions)
        assert len(records) == 1
        assert records[0].token_lookup_hash != logged_in.access_token

        assert await service.revoke(logged_in.access_token)
        assert await service.authenticate(logged_in.access_token) is None


@pytest.mark.asyncio
async def test_admin_rejects_wrong_password_and_unknown_username(
    admin_session_factory,
) -> None:
    async with admin_session_factory() as session:
        session.add(
            AdminUser(
                username="secure.admin",
                password_hash=hash_admin_password("safe-long-passphrase-2026!"),
                role="super_admin",
            )
        )
        await session.commit()
        service = AdminAuthService(session=session, settings=make_settings())

        with pytest.raises(InvalidAdminCredentials):
            await service.login("secure.admin", "wrong-password")

        with pytest.raises(InvalidAdminCredentials):
            await service.login("missing.admin", "wrong-password")


def test_admin_password_requires_minimum_length() -> None:
    with pytest.raises(ValueError):
        hash_admin_password("short")
