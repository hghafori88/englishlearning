import asyncio
import os

from sqlalchemy import select

from backend.app.admin.security import hash_admin_password
from backend.app.db.session import get_session_factory
from backend.app.models import AdminUser


async def bootstrap_admin() -> None:
    username = os.environ.get("ADMIN_BOOTSTRAP_USERNAME", "").strip().lower()
    password = os.environ.get("ADMIN_BOOTSTRAP_PASSWORD", "")

    if not username or len(username) < 3 or len(username) > 80:
        raise SystemExit("ADMIN_BOOTSTRAP_USERNAME must be 3 to 80 characters.")
    if not password:
        raise SystemExit("ADMIN_BOOTSTRAP_PASSWORD is required.")
    password_hash = hash_admin_password(password)

    async with get_session_factory()() as session:
        existing = await session.scalar(
            select(AdminUser).where(AdminUser.username == username)
        )
        if existing is not None:
            raise SystemExit("An admin account with this username already exists.")

        session.add(
            AdminUser(
                username=username,
                password_hash=password_hash,
                role="super_admin",
                is_active=True,
            )
        )
        await session.commit()

    print("Initial super-admin account created. Keep the credentials in your secret manager.")


if __name__ == "__main__":
    asyncio.run(bootstrap_admin())
