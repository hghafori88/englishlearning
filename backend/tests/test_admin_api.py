from datetime import UTC, datetime, timedelta

import httpx
import pytest
import pytest_asyncio
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from backend.app.admin.security import AdminAuthService, hash_admin_password
from backend.app.core.config import Settings, get_settings
from backend.app.db.base import Base
from backend.app.db.session import get_db_session
from backend.app.main import app
from backend.app.models import AdminUser


@pytest_asyncio.fixture
async def admin_api_context():
    engine = create_async_engine("sqlite+aiosqlite:///:memory:")
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(engine, expire_on_commit=False)
    settings = Settings(admin_session_hash_pepper="a" * 32)

    async with factory() as session:
        session.add(
            AdminUser(
                username="curriculum.admin",
                password_hash=hash_admin_password("long-admin-passphrase-2026!"),
                role="content_admin",
                is_active=True,
            )
        )
        await session.commit()
        service = AdminAuthService(session=session, settings=settings)
        result = await service.login("curriculum.admin", "long-admin-passphrase-2026!")
        token = result.access_token

    async def override_session():
        async with factory() as session:
            yield session

    app.dependency_overrides[get_db_session] = override_session
    app.dependency_overrides[get_settings] = lambda: settings

    yield {"token": token}

    app.dependency_overrides.clear()
    await engine.dispose()


@pytest.mark.asyncio
async def test_admin_curriculum_crud_requires_admin_session(admin_api_context) -> None:
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        unauthenticated = await client.get("/api/v1/admin/curriculum/objectives")
        assert unauthenticated.status_code in {401, 403}

        headers = {"Authorization": f"Bearer {admin_api_context['token']}"}
        created = await client.post(
            "/api/v1/admin/curriculum/objectives",
            headers=headers,
            json={
                "code": "VOC-FRUIT-001",
                "title": "Fruit words",
                "description": "Recognize a small set of familiar fruit words.",
                "skill": "vocabulary",
                "age_band": "6-8",
                "level": "pre_a1",
                "sequence_order": 90,
            },
        )
        assert created.status_code == 201
        objective_id = created.json()["id"]

        listed = await client.get("/api/v1/admin/curriculum/objectives", headers=headers)
        assert any(row["id"] == objective_id for row in listed.json())

        updated = await client.patch(
            f"/api/v1/admin/curriculum/objectives/{objective_id}",
            headers=headers,
            json={"title": "Fruit vocabulary"},
        )
        assert updated.status_code == 200
        assert updated.json()["title"] == "Fruit vocabulary"

        archived = await client.delete(
            f"/api/v1/admin/curriculum/objectives/{objective_id}",
            headers=headers,
        )
        assert archived.status_code == 204

        final_list = await client.get("/api/v1/admin/curriculum/objectives", headers=headers)
        archived_row = next(row for row in final_list.json() if row["id"] == objective_id)
        assert archived_row["is_active"] is False
