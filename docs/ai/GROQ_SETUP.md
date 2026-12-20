# GroqCloud — Free-tier text AI setup

## What is integrated

The backend contains a provider adapter for Groq's OpenAI-compatible Chat Completions API.

- Provider: GroqCloud
- Default model: `openai/gpt-oss-20b`
- Endpoint: `https://api.groq.com/openai/v1/chat/completions`
- Initial capability: text-only tutor replies
- No provider key is bundled into Flutter, parent web, admin web, or the Git repository.
- The API key is read only by the backend from `GROQ_API_KEY`.

The model is configurable through `GROQ_MODEL`; the adapter remains behind the provider-independent AI Gateway.

## Create and configure a free API key

1. Create/sign in to a GroqCloud account at [console.groq.com](https://console.groq.com/).
2. Open [API Keys](https://console.groq.com/keys) and create a key.
3. On the backend host only, set `GROQ_API_KEY` to that key.
4. Keep `GROQ_MODEL=openai/gpt-oss-20b` unless the current Groq model catalogue indicates a supported replacement.
5. Restart the backend and verify a parent-authorized tutor request after explicit personalization consent.

For local development, put the key in the untracked root `.env` file. Never commit it, put it in a web/mobile build, expose it to browser JavaScript, or paste it into source code.

## Current free-tier constraints

Groq's live rate-limit documentation currently lists the free-tier limits for `openai/gpt-oss-20b` as:

- 10 requests per minute
- 100 requests per day
- 8,000 tokens per minute
- 200,000 tokens per day

Limits apply at the Groq organization/model level and can change. The account's Limits page is authoritative. When the provider returns HTTP 429, the backend returns a controlled 429 response; the app should ask the user to retry later. Do not retry in a tight loop.

The free tier is suitable for engineering integration, internal testing and a small pilot, not a guaranteed production capacity or unlimited free service.

## Child privacy requirements

This is a third-party hosted AI service. Before real child usage:

- Obtain and record the parent's explicit `personalization` consent; the tutor endpoint rejects requests without the latest granted consent.
- Send only the short learning message and a fixed tutor instruction. Do not send the child's name, phone number, address, school, parent identifiers, account identifiers, raw audio, or full profile.
- Do not store tutor messages or responses in application logs.
- Review Groq's current privacy terms and enable Zero Data Retention in the Groq console where available before any pilot involving child content.
- Complete the product's legal/privacy review for the countries where children and parents are located.
- Keep a parent-controlled non-AI activity path available when the provider is unavailable.

Groq states that inference inputs/outputs are not retained by default, but limited retention may occur for reliability or abuse monitoring (up to 30 days under the Trust Center FAQ); ZDR controls are available. Confirm the current terms directly before launch.

## Important scope boundary

This integration is LLM text generation only. It does not provide ASR, TTS, or validated pronunciation assessment. A generated answer is not an educational assessment result. The application must continue to use its own reviewed curriculum and server-side evidence rules for progress and mastery.

## References

- [Groq OpenAI compatibility](https://console.groq.com/docs/openai)
- [Groq supported models](https://console.groq.com/docs/models)
- [Groq free-tier rate limits](https://console.groq.com/docs/rate-limits)
- [Groq data controls](https://console.groq.com/docs/your-data)
- [Groq Trust Center FAQ](https://trust.groq.com/faq)
