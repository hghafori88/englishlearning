import httpx
import pytest

from backend.app.ai.contracts import LLMMessage, LLMRequest
from backend.app.ai.gateway import AIProviderUnavailable
from backend.app.ai.groq import AIProviderRateLimited, GroqLLMProvider


def _request() -> LLMRequest:
    return LLMRequest(
        messages=(LLMMessage(role="user", content="Say hello in simple English."),),
        max_output_tokens=64,
    )


@pytest.mark.asyncio
async def test_groq_provider_sends_chat_request_and_parses_usage() -> None:
    seen: dict = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        seen["authorization"] = request.headers["Authorization"]
        seen["payload"] = __import__("json").loads(request.content)
        return httpx.Response(
            200,
            json={
                "model": "openai/gpt-oss-20b",
                "choices": [{"message": {"content": "Hello!"}}],
                "usage": {"prompt_tokens": 11, "completion_tokens": 4},
            },
        )

    provider = GroqLLMProvider(
        api_key="test-key",
        transport=httpx.MockTransport(handler),
    )
    result = await provider.complete(_request())

    assert seen["url"] == "https://api.groq.com/openai/v1/chat/completions"
    assert seen["authorization"] == "Bearer test-key"
    assert seen["payload"]["model"] == "openai/gpt-oss-20b"
    assert seen["payload"]["max_completion_tokens"] == 64
    assert result.content == "Hello!"
    assert result.usage.provider == "groq"
    assert result.usage.input_units == 11
    assert result.usage.output_units == 4


@pytest.mark.asyncio
async def test_groq_provider_maps_free_tier_rate_limit() -> None:
    provider = GroqLLMProvider(
        api_key="test-key",
        transport=httpx.MockTransport(
            lambda request: httpx.Response(429, json={"error": "quota"})
        ),
    )
    with pytest.raises(AIProviderRateLimited):
        await provider.complete(_request())


@pytest.mark.asyncio
async def test_groq_provider_does_not_expose_upstream_error_body() -> None:
    provider = GroqLLMProvider(
        api_key="test-key",
        transport=httpx.MockTransport(
            lambda request: httpx.Response(500, json={"error": "private upstream detail"})
        ),
    )
    with pytest.raises(AIProviderUnavailable) as error:
        await provider.complete(_request())

    assert "private upstream detail" not in str(error.value)


@pytest.mark.asyncio
async def test_groq_provider_rejects_malformed_response() -> None:
    provider = GroqLLMProvider(
        api_key="test-key",
        transport=httpx.MockTransport(lambda request: httpx.Response(200, json={})),
    )
    with pytest.raises(AIProviderUnavailable):
        await provider.complete(_request())
