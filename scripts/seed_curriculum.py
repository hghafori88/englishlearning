import asyncio
import json
from pathlib import Path

from backend.app.db.session import get_session_factory
from backend.app.models import LearningObjective

from sqlalchemy import select


async def seed_curriculum() -> None:
    seed_file = (
        Path(__file__).resolve().parents[1]
        / "curriculum"
        / "seed"
        / "initial_objectives.json"
    )
    objectives = json.loads(seed_file.read_text(encoding="utf-8"))

    async with get_session_factory()() as session:
        for item in objectives:
            existing = await session.scalar(
                select(LearningObjective).where(LearningObjective.code == item["code"])
            )
            if existing is None:
                session.add(LearningObjective(**item))
        await session.commit()


if __name__ == "__main__":
    asyncio.run(seed_curriculum())
