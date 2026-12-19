from functools import lru_cache

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

from backend.app.core.config import get_settings


@lru_cache
def get_engine() -> AsyncEngine:
    return create_async_engine(get_settings().database_url, pool_pre_ping=True)


async def check_database_connection() -> bool:
    async with get_engine().connect() as connection:
        result = await connection.execute(text("SELECT 1"))
        return result.scalar_one() == 1
