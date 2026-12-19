import asyncio
from time import perf_counter

from backend.app.ai.contracts import (
    AI_OPERATION,
    ASRProvider,
    ASRRequest,
    ASRResult,
    LLMProvider,
    LLMRequest,
    LLMResult,
    PronunciationProvider,
    PronunciationRequest,
    PronunciationResult,
    TTSProvider,
    TTSRequest,
    TTSResult,
    UsageMetrics,
    UsageRecorder,
)


class AIProviderUnavailable(RuntimeError):
    """Raised when an external AI provider is not configured or available."""


class AIProviderTimeout(RuntimeError):
    """Raised when an AI provider exceeds the configured request timeout."""


class MissingProvider:
    async def transcribe(self, request: ASRRequest) -> ASRResult:
        del request
        raise AIProviderUnavailable("ASR provider is not configured.")

    async def synthesize(self, request: TTSRequest) -> TTSResult:
        del request
        raise AIProviderUnavailable("TTS provider is not configured.")

    async def complete(self, request: LLMRequest) -> LLMResult:
        del request
        raise AIProviderUnavailable("LLM provider is not configured.")

    async def assess(self, request: PronunciationRequest) -> PronunciationResult:
        del request
        raise AIProviderUnavailable("Pronunciation assessment provider is not configured.")


class AIGateway:
    def __init__(
        self,
        *,
        asr_provider: ASRProvider | None = None,
        tts_provider: TTSProvider | None = None,
        llm_provider: LLMProvider | None = None,
        pronunciation_provider: PronunciationProvider | None = None,
        usage_recorder: UsageRecorder | None = None,
        timeout_seconds: float = 15.0,
    ) -> None:
        if timeout_seconds <= 0:
            raise ValueError("AI provider timeout must be greater than zero.")
        missing = MissingProvider()
        self.asr_provider = asr_provider or missing
        self.tts_provider = tts_provider or missing
        self.llm_provider = llm_provider or missing
        self.pronunciation_provider = pronunciation_provider or missing
        self.usage_recorder = usage_recorder
        self.timeout_seconds = timeout_seconds

    async def _run(self, operation: AI_OPERATION, call):
        started = perf_counter()
        try:
            result = await asyncio.wait_for(call(), timeout=self.timeout_seconds)
        except TimeoutError as exc:
            raise AIProviderTimeout(f"{operation} provider timed out.") from exc

        if self.usage_recorder is not None:
            latency_ms = round((perf_counter() - started) * 1000)
            await self.usage_recorder.record(operation, result.usage, latency_ms)
        return result

    async def transcribe(self, request: ASRRequest) -> ASRResult:
        return await self._run(
            "asr",
            lambda: self.asr_provider.transcribe(request),
        )

    async def synthesize(self, request: TTSRequest) -> TTSResult:
        return await self._run(
            "tts",
            lambda: self.tts_provider.synthesize(request),
        )

    async def complete(self, request: LLMRequest) -> LLMResult:
        if not request.messages:
            raise ValueError("LLM request must include at least one message.")
        if request.max_output_tokens < 1 or request.max_output_tokens > 512:
            raise ValueError("LLM output token limit must be between 1 and 512.")
        return await self._run(
            "llm",
            lambda: self.llm_provider.complete(request),
        )

    async def assess_pronunciation(
        self,
        request: PronunciationRequest,
    ) -> PronunciationResult:
        return await self._run(
            "pronunciation",
            lambda: self.pronunciation_provider.assess(request),
        )
