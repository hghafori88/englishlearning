from typing import Annotated, Literal
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Response, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.admin.dependencies import require_content_admin
from backend.app.admin.security import AdminPrincipal
from backend.app.db.session import get_db_session
from backend.app.models import LearningObjective

router = APIRouter(prefix="/admin/curriculum", tags=["admin-curriculum"])
AdminDep = Annotated[AdminPrincipal, Depends(require_content_admin)]
DbSessionDep = Annotated[AsyncSession, Depends(get_db_session)]

Skill = Literal[
    "vocabulary",
    "listening",
    "speaking",
    "phonics",
    "sentence_building",
    "reading",
]
AgeBand = Literal["6-8"]


class ObjectiveCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    code: str = Field(min_length=3, max_length=64, pattern=r"^[A-Z0-9][A-Z0-9_-]+$")
    title: str = Field(min_length=1, max_length=160)
    description: str = Field(min_length=1, max_length=4000)
    skill: Skill
    age_band: AgeBand = "6-8"
    level: Literal["pre_a1", "a1"] = "pre_a1"
    sequence_order: int = Field(ge=0, le=10000)


class ObjectiveUpdateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    title: str | None = Field(default=None, min_length=1, max_length=160)
    description: str | None = Field(default=None, min_length=1, max_length=4000)
    skill: Skill | None = None
    age_band: AgeBand | None = None
    level: Literal["pre_a1", "a1"] | None = None
    sequence_order: int | None = Field(default=None, ge=0, le=10000)
    is_active: bool | None = None


class ObjectiveResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    code: str
    title: str
    description: str
    skill: str
    age_band: str
    level: str
    sequence_order: int
    is_active: bool


@router.get("/objectives", response_model=list[ObjectiveResponse])
async def list_objectives(
    _admin: AdminDep,
    session: DbSessionDep,
) -> list[LearningObjective]:
    result = await session.scalars(
        select(LearningObjective).order_by(
            LearningObjective.sequence_order.asc(),
            LearningObjective.code.asc(),
        )
    )
    return list(result)


@router.post(
    "/objectives",
    response_model=ObjectiveResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_objective(
    payload: ObjectiveCreateRequest,
    _admin: AdminDep,
    session: DbSessionDep,
) -> LearningObjective:
    existing = await session.scalar(
        select(LearningObjective).where(LearningObjective.code == payload.code)
    )
    if existing is not None:
        raise HTTPException(status_code=409, detail="Objective code already exists.")

    objective = LearningObjective(**payload.model_dump())
    session.add(objective)
    await session.commit()
    await session.refresh(objective)
    return objective


@router.patch("/objectives/{objective_id}", response_model=ObjectiveResponse)
async def update_objective(
    objective_id: UUID,
    payload: ObjectiveUpdateRequest,
    _admin: AdminDep,
    session: DbSessionDep,
) -> LearningObjective:
    objective = await session.get(LearningObjective, objective_id)
    if objective is None:
        raise HTTPException(status_code=404, detail="Learning objective not found.")

    for field, value in payload.model_dump(exclude_unset=True, exclude_none=True).items():
        setattr(objective, field, value)

    await session.commit()
    await session.refresh(objective)
    return objective


@router.delete(
    "/objectives/{objective_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def archive_objective(
    objective_id: UUID,
    _admin: AdminDep,
    session: DbSessionDep,
) -> Response:
    objective = await session.get(LearningObjective, objective_id)
    if objective is None:
        raise HTTPException(status_code=404, detail="Learning objective not found.")
    objective.is_active = False
    await session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
