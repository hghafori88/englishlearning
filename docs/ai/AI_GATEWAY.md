# AI Gateway Specification

## Required provider contracts

- ASR: audio-to-text with language, duration, confidence, and provider metadata.
- TTS: text-to-audio with voice and locale configuration.
- LLM: bounded generation for age-appropriate dialogue and feedback.
- Pronunciation assessment: explicit phoneme/word/utterance scoring signals when supported.
- Embeddings: optional and only where a validated retrieval use case requires them.

## Design rules

- Vendor SDKs stay inside adapters.
- Use timeouts, bounded retries, circuit breaking where justified, and provider health reporting.
- Record request purpose, provider/model, latency, token/audio usage, and estimated cost without logging raw child audio or unnecessary personal data.
- Enforce per-account and global usage budgets.
- Minimize child context sent to providers; use pseudonymous internal IDs where correlation is required.
- Provide deterministic local adapters for tests; they must never be exposed as real production AI.
- If an AI provider is unavailable, the application must still offer non-AI learning activities.

## Important distinction

ASR transcription quality is not equivalent to pronunciation quality. Pronunciation assessment requires a dedicated and validated signal and must be evaluated for the target age, accent, device, and acoustic conditions. Do not label a child as mispronouncing solely because ASR returned an unexpected transcript.

## First real provider — GroqCloud

The first hosted LLM adapter is GroqCloud, implemented in `backend/app/ai/groq.py` and wired through `backend/app/ai/dependencies.py`. The default model is `openai/gpt-oss-20b`. The parent-authenticated tutor endpoint requires the latest explicit `personalization` consent and sends only a short user message plus a fixed child-safe instruction. It does not send the child's profile or identifiers and does not persist conversation content.

This is text generation only, not ASR, TTS, or pronunciation assessment. Configure `GROQ_API_KEY` server-side. See [Groq setup and privacy notes](GROQ_SETUP.md).