from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.ai.contracts import LLMMessage, LLMRequest
from backend.app.ai.dependencies import get_ai_gateway
from backend.app.ai.gateway import (
    AIGateway,
    AIProviderTimeout,
    AIProviderUnavailable,
)
from backend.app.ai.groq import AIProviderRateLimited
from backend.app.auth.dependencies import get_current_parent_id
from backend.app.db.session import get_db_session
from backend.app.models import Child, ConsentRecord

router = APIRouter(tags=["ai-tutor"])
ParentIdDep = Annotated[UUID, Depends(get_current_parent_id)]
DbSessionDep = Annotated[AsyncSession, Depends(get_db_session)]
AIGatewayDep = Annotated[AIGateway, Depends(get_ai_gateway)]

CHILD_TUTOR_SYSTEM_PROMPT = """You are a kind, patient English tutor for a child aged 6 to 8.
Teach simple English with short sentences and familiar vocabulary.
Use encouraging, non-judgmental language. Never shame or pressure the child.
Ask only one simple question at a time. Keep replies to at most 3 short sentences.
If the child writes in Persian, you may briefly explain in simple Persian, then return
to a simple English example. Do not request or reveal names, addresses, phone numbers,
school details, photographs, passwords, or other personal information.
Do not discuss sexual content, violence, self-harm, drugs, politics, religion, or
other adult topics. If asked about an unsafe or adult topic, politely decline and
redirect to a harmless English-learning activity.
Do not claim to be human, a parent, or a real-world friend. Do not diagnose or assess
a child's abilities from a single answer. Focus only on the language-learning task."""


class TutorMessageRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    message: str = Field(min_length=1, max_length=400)


class TutorMessageResponse(BaseModel):
    reply: str
    provider: str
    model: str


@router.post(
    "/children/{child_id}/ai/tutor",
    response_model=TutorMessageResponse,
    status_code=status.HTTP_200_OK,
)
async def send_tutor_message(
    child_id: UUID,
    payload: TutorMessageRequest,
    parent_id: ParentIdDep,
    session: DbSessionDep,
    gateway: AIGatewayDep,
) -> TutorMessageResponse:
    owned_child = await session.scalar(
        select(Child.id).where(
            Child.id == child_id,
            Child.parent_id == parent_id,
            Child.is_active.is_(True),
        )
    )
    if owned_child is None:
        raise HTTPException(status_code=404, detail="Child profile not found.")

    # Only the latest explicit parent decision for AI personalization is authoritative.
    consent = await session.scalar(
        select(ConsentRecord)
        .where(
            ConsentRecord.child_id == child_id,
            ConsentRecord.parent_id == parent_id,
            ConsentRecord.purpose == "personalization",
        )
        .order_by(ConsentRecord.recorded_at.desc())
        .limit(1)
    )
    if consent is None or not consent.granted:
        raise HTTPException(
            status_code=403,
            detail="Parent consent for AI-assisted personalization is required.",
        )

    try:
        result = await gateway.complete(
            LLMRequest(
                messages=(
                    LLMMessage(role="system", content=CHILD_TUTOR_SYSTEM_PROMPT),
                    LLMMessage(role="user", content=payload.message),
                ),
                max_output_tokens=128,
                temperature=0.4,
            )
        )
    except AIProviderRateLimited as exc:
        raise HTTPException(
            status_code=429,
            detail="The free AI provider quota has been reached. Please try again later.",
            headers={"Retry-After": "60"},
        ) from exc
    except AIProviderTimeout as exc:
        raise HTTPException(
            status_code=504,
            detail="The AI tutor took too long to respond. Please try again.",
        ) from exc
    except AIProviderUnavailable as exc:
        raise HTTPException(
            status_code=503,
            detail="The AI tutor is temporarily unavailable.",
        ) from exc

    return TutorMessageResponse(
        reply=result.content,
        provider=result.usage.provider,
        model=result.usage.model,
    )
