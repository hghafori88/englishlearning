# Risk Register

| ID | Risk | Impact | Likelihood | Mitigation | Status |
|---|---|---:|---:|---|---|
| R-001 | Child speech may be misrecognized by general ASR systems | High | High | Evaluate with consented child speech; separate transcription from pronunciation scoring; allow touch alternatives | OPEN |
| R-002 | AI feedback may be inaccurate or age-inappropriate | High | Medium | Bounded prompts, reviewed curriculum, safety checks, deterministic fallbacks, parent reporting | OPEN |
| R-003 | Child personal data or audio may be over-collected or retained | Critical | Medium | Data minimization, purpose limitation, short retention, access controls, deletion workflows, privacy review | OPEN |
| R-004 | Provider lock-in or pricing/model changes | Medium | High | Provider-neutral adapters, budget limits, usage accounting, fallback content | OPEN |
| R-005 | Network or AI provider outage interrupts lessons | Medium | Medium | Offline-capable preloaded activities and non-AI learning path | OPEN |
| R-006 | OTP provider unavailable in launch region | High | Medium | Abstract delivery provider; local test adapter only in non-production; verify real delivery before release | OPEN |
| R-007 | iOS build/signing cannot be completed outside macOS/Xcode | Medium | High | Use a macOS CI runner or verified Apple build environment | OPEN |
| R-008 | Learning analytics confuse completion or rewards with proficiency | High | Medium | Store evidence events separately; add repeated-performance and delayed/transfer tests | OPEN |
| R-009 | Parent/child tenant isolation defect exposes another child's data | Critical | Medium | Ownership-scoped queries and negative authorization tests | OPEN |
| R-010 | Voice processing or storage costs exceed budget | Medium | Medium | Usage budgets, short recordings, retention caps, provider routing, non-AI alternatives | OPEN |

Risks are not resolved merely because a mitigation is documented. Each requires implementation evidence and tests where applicable.
