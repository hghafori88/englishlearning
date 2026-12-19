import asyncio

import pytest

from backend.app.ai.contracts import (
    LLMMessage,
    LLMRequest,
    LLMResult,
    UsageMetrics,
)
from backend.app.ai.gateway import (
    AIGateway,
    AIProviderTimeout,
    AIProviderUnavailable,
)


class FixedLLMProvider:
    async def complete(self, request: LLMRequest) -> LLMResult:
        assert request.messages
        return LLMResult(
            content="Hello!",
            usage=UsageMetrics(provider="fixture", model="fixed", input_units=4, output_units=2),
        )


class SlowLLMProvider:
    async def complete(self, request: LLMRequest) -> LLMResult:
        del request
        await asyncio.sleep(0.05)
        return LLMResult(content="late", usage=UsageMetrics(provider="slow", model="slow"))


class RecordingUsageSink:
    def __init__(self) -> None:
        self.records = []

    async def record(self, operation, metrics, latency_ms) -> None:
        self.records.append((operation, metrics, latency_ms))


@pytest.mark.asyncio
async def test_gateway_uses_provider_and_records_usage() -> None:
    sink = RecordingUsageSink()
    gateway = AIGateway(
        llm_provider=FixedLLMProvider(),
        usage_recorder=sink,
        timeout_seconds=1,
    )
    result = await gateway.complete(
        LLMRequest(messages=(LLMMessage(role="user", content="Say hello."),))
    )

    assert result.content == "Hello!"
    assert len(sink.records) == 1
    assert sink.records[0][0] == "llm"


@pytest.mark.asyncio
async def test_gateway_fails_closed_without_a_provider() -> None:
    gateway = AIGateway()
    with pytest.raises(AIProviderUnavailable):
        await gateway.complete(
            LLMRequest(messages=(LLMMessage(role="user", content="Hello"),))
        )


@pytest.mark.asyncio
async def test_gateway_enforces_provider_timeout() -> None:
    gateway = AIGateway(llm_provider=SlowLLMProvider(), timeout_seconds=0.001)
    with pytest.raises(AIProviderTimeout):
        await gateway.complete(
            LLMRequest(messages=(LLMMessage(role="user", content="Hello"),))
        )


def test_gateway_rejects_empty_llm_request() -> None:
    gateway = AIGateway()
    with pytest.raises(ValueError):
        import asyncio

        asyncio.run(gateway.complete(LLMRequest(messages=())))
