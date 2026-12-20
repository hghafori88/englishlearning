from __future__ import annotations

from typing import Any

import httpx

from backend.app.ai.contracts import LLMMessage, LLMRequest, LLMResult, UsageMetrics
from backend.app.ai.gateway import AIProviderUnavailable


class AIProviderRateLimited(RuntimeError):
    """Raised when the upstream AI provider rejects a request due to its quota."""


class GroqLLMProvider:
    """Minimal OpenAI-compatible Groq chat-completions adapter.

    This adapter intentionally sends only the messages supplied by the backend.
    Callers must never include child names, contact details, raw audio, or other
    direct identifiers in those messages.
    """

    def __init__(
        self,
        *,
        api_key: str,
        model: str = "openai/gpt-oss-20b",
        base_url: str = "https://api.groq.com/openai/v1",
        timeout_seconds: float = 12.0,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        if not api_key.strip():
            raise ValueError("Groq API key must not be empty.")
        if not model.strip():
            raise ValueError("Groq model must not be empty.")
        if timeout_seconds <= 0:
            raise ValueError("Groq timeout must be greater than zero.")
        self.api_key = api_key
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.timeout_seconds = timeout_seconds
        self.transport = transport

    async def complete(self, request: LLMRequest) -> LLMResult:
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": [
                {"role": message.role, "content": message.content}
                for message in request.messages
            ],
            "max_completion_tokens": request.max_output_tokens,
            "temperature": request.temperature,
            "stream": False,
        }
        try:
            async with httpx.AsyncClient(
                timeout=self.timeout_seconds,
                transport=self.transport,
            ) as client:
                response = await client.post(
                    f"{self.base_url}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                    },
                    json=payload,
                )
        except httpx.TimeoutException as exc:
            raise TimeoutError("Groq request timed out.") from exc
        except httpx.HTTPError as exc:
            raise AIProviderUnavailable("Groq could not be reached.") from exc

        if response.status_code == 429:
            raise AIProviderRateLimited("Groq free-tier quota was reached.")
        if response.is_error:
            # Do not forward upstream response bodies; they may contain request metadata.
            raise AIProviderUnavailable(
                f"Groq returned an upstream HTTP {response.status_code} error."
            )

        try:
            data = response.json()
            content = data["choices"][0]["message"]["content"]
            usage_data = data.get("usage") or {}
            if not isinstance(content, str) or not content.strip():
                raise ValueError("Groq returned an empty completion.")
        except (ValueError, KeyError, IndexError, TypeError) as exc:
            raise AIProviderUnavailable("Groq returned an invalid response.") from exc

        return LLMResult(
            content=content.strip(),
            usage=UsageMetrics(
                provider="groq",
                model=str(data.get("model") or self.model),
                input_units=int(usage_data.get("prompt_tokens") or 0),
                output_units=int(usage_data.get("completion_tokens") or 0),
            ),
        )
