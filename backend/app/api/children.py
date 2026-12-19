from datetime import datetime
from typing import Annotated, Literal
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Response, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.auth.dependencies import get_current_parent_id
from backend.app.db.session import get_db_session
from backend.app.models import Child, ConsentRecord

router = APIRouter(prefix="/children", tags=["children"])
ParentIdDep = Annotated[UUID, Depends(get_current_parent_id)]
DbSessionDep = Annotated[AsyncSession, Depends(get_db_session)]
ConsentPurpose = Literal["account", "personalization", "voice_processing", "analytics"]


class ChildCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    display_name: str = Field(min_length=1, max_length=80)
    age_band: Literal["6-8"] = "6-8"
    learning_locale: Literal["en"] = "en"
    interface_locale: Literal["fa-IR"] = "fa-IR"


class ChildUpdateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    display_name: str = Field(min_length=1, max_length=80)


class ChildResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    display_name: str
    age_band: str
    learning_locale: str
    interface_locale: str
    is_active: bool
    created_at: datetime
    updated_at: datetime


class ConsentCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    purpose: ConsentPurpose
    policy_version: str = Field(min_length=1, max_length=32)
    granted: bool


class ConsentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    child_id: UUID
    parent_id: UUID
    purpose: str
    policy_version: str
    granted: bool
    recorded_at: datetime


async def get_owned_child(
    session: AsyncSession,
    parent_id: UUID,
    child_id: UUID,
) -> Child:
    result = await session.execute(
        select(Child).where(
            Child.id == child_id,
            Child.parent_id == parent_id,
            Child.is_active.is_(True),
        )
    )
    child = result.scalar_one_or_none()
    if child is None:
        raise HTTPException(status_code=404, detail="Child profile not found.")
    return child


@router.get("", response_model=list[ChildResponse])
async def list_children(
    parent_id: ParentIdDep,
    session: DbSessionDep,
) -> list[Child]:
    result = await session.scalars(
        select(Child)
        .where(Child.parent_id == parent_id, Child.is_active.is_(True))
        .order_by(Child.created_at.asc())
    )
    return list(result)


@router.post(
    "",
    response_model=ChildResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_child(
    payload: ChildCreateRequest,
    parent_id: ParentIdDep,
    session: DbSessionDep,
) -> Child:
    child = Child(
        parent_id=parent_id,
        display_name=payload.display_name,
        age_band=payload.age_band,
        learning_locale=payload.learning_locale,
        interface_locale=payload.interface_locale,
    )
    session.add(child)
    await session.commit()
    await session.refresh(child)
    return child


@router.get("/{child_id}", response_model=ChildResponse)
async def read_child(
    child_id: UUID,
    parent_id: ParentIdDep,
    session: DbSessionDep,
) -> Child:
    return await get_owned_child(session, parent_id, child_id)


@router.patch("/{child_id}", response_model=ChildResponse)
async def update_child(
    child_id: UUID,
    payload: ChildUpdateRequest,
    parent_id: ParentIdDep,
    session: DbSessionDep,
) -> Child:
    child = await get_owned_child(session, parent_id, child_id)
    child.display_name = payload.display_name
    await session.commit()
    await session.refresh(child)
    return child


@router.delete("/{child_id}", status_code=status.HTTP_204_NO_CONTENT)
async def deactivate_child(
    child_id: UUID,
    parent_id: ParentIdDep,
    session: DbSessionDep,
) -> Response:
    child = await get_owned_child(session, parent_id, child_id)
    child.is_active = False
    await session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post(
    "/{child_id}/consents",
    response_model=ConsentResponse,
    status_code=status.HTTP_201_CREATED,
)
async def record_consent(
    child_id: UUID,
    payload: ConsentCreateRequest,
    parent_id: ParentIdDep,
    session: DbSessionDep,
) -> ConsentRecord:
    await get_owned_child(session, parent_id, child_id)
    record = ConsentRecord(
        child_id=child_id,
        parent_id=parent_id,
        purpose=payload.purpose,
        policy_version=payload.policy_version,
        granted=payload.granted,
    )
    session.add(record)
    await session.commit()
    await session.refresh(record)
    return record


@router.get("/{child_id}/consents", response_model=list[ConsentResponse])
async def list_consents(
    child_id: UUID,
    parent_id: ParentIdDep,
    session: DbSessionDep,
) -> list[ConsentRecord]:
    await get_owned_child(session, parent_id, child_id)
    result = await session.scalars(
        select(ConsentRecord)
        .where(ConsentRecord.child_id == child_id, ConsentRecord.parent_id == parent_id)
        .order_by(ConsentRecord.recorded_at.desc())
    )
    return list(result)
