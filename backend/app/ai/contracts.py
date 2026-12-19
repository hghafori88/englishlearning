from dataclasses import dataclass
from typing import Literal, Protocol

AI_OPERATION = Literal["asr", "tts", "llm", "pronunciation"]


@dataclass(frozen=True)
class UsageMetrics:
    provider: str
    model: str
    input_units: int = 0
    output_units: int = 0
    audio_duration_ms: int = 0
    estimated_cost_minor_units: int | None = None
    cost_currency: str | None = None


@dataclass(frozen=True)
class ASRRequest:
    audio: bytes
    content_type: str
    locale: str = "en"


@dataclass(frozen=True)
class ASRResult:
    transcript: str
    confidence: float | None
    usage: UsageMetrics


@dataclass(frozen=True)
class TTSRequest:
    text: str
    locale: str = "en"
    voice_id: str | None = None


@dataclass(frozen=True)
class TTSResult:
    audio: bytes
    content_type: str
    usage: UsageMetrics


@dataclass(frozen=True)
class LLMMessage:
    role: Literal["system", "user", "assistant"]
    content: str


@dataclass(frozen=True)
class LLMRequest:
    messages: tuple[LLMMessage, ...]
    max_output_tokens: int = 256
    temperature: float = 0.3


@dataclass(frozen=True)
class LLMResult:
    content: str
    usage: UsageMetrics


@dataclass(frozen=True)
class PronunciationRequest:
    audio: bytes
    expected_text: str
    locale: str = "en"
    age_band: str = "6-8"


@dataclass(frozen=True)
class PronunciationResult:
    assessment_available: bool
    validated_for_target_age: bool
    overall_score: float | None
    feedback_code: str | None
    usage: UsageMetrics


class ASRProvider(Protocol):
    async def transcribe(self, request: ASRRequest) -> ASRResult: ...


class TTSProvider(Protocol):
    async def synthesize(self, request: TTSRequest) -> TTSResult: ...


class LLMProvider(Protocol):
    async def complete(self, request: LLMRequest) -> LLMResult: ...


class PronunciationProvider(Protocol):
    async def assess(self, request: PronunciationRequest) -> PronunciationResult: ...


class UsageRecorder(Protocol):
    async def record(
        self,
        operation: AI_OPERATION,
        metrics: UsageMetrics,
        latency_ms: int,
    ) -> None: ...
