from typing import Annotated

from fastapi import Depends

from backend.app.ai.gateway import AIGateway
from backend.app.ai.groq import GroqLLMProvider
from backend.app.core.config import Settings, get_settings


def get_ai_gateway(
    settings: Annotated[Settings, Depends(get_settings)],
) -> AIGateway:
    """Build the provider-independent gateway from server-side configuration."""
    llm_provider = None
    if settings.groq_api_key:
        llm_provider = GroqLLMProvider(
            api_key=settings.groq_api_key,
            model=settings.groq_model,
            timeout_seconds=settings.groq_timeout_seconds,
        )
    return AIGateway(
        llm_provider=llm_provider,
        timeout_seconds=settings.groq_timeout_seconds,
    )
