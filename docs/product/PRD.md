# Product Requirements Document — English Learning Platform

**Version:** 1.0 baseline reconstruction  
**Date:** 2026-12-20  
**Source note:** The GitHub repository was initially empty. This document reconstructs the approved product decisions available to the engineering workspace; it should be reconciled with any separately maintained canonical PRD before launch.

## 1. Product vision

Deliver an adaptive English-learning companion for young children that behaves like a consistent, supportive teacher: it remembers relevant learning evidence, notices recurring difficulties, selects appropriate practice, and adjusts pace without turning learning into a stressful competition.

## 2. Audience and launch scope

- MVP: Persian-speaking children aged 6–8 and their parents.
- Future expansion: ages 3–12, after age-specific curriculum and UX validation.
- Learning language: English.
- Parent interface: Persian, right-to-left.
- Child experience: simple English, image/audio-led interaction, with Persian support when necessary.

## 3. Platforms and architecture

- Child-facing application: Flutter for Android and iOS.
- Parent experience: responsive web application.
- Administration: separate responsive web application with stricter role controls.
- Backend: Python/FastAPI and PostgreSQL.
- Initial backend architecture: modular monolith with clear domain boundaries.
- AI: provider-independent gateway for speech recognition, speech synthesis, language model interaction, and pronunciation assessment.

## 4. Educational model

Use a hybrid teaching model:
- Human-designed curriculum, learning objectives, progression rules, and quality constraints.
- AI adapts practice selection, pacing, examples, and bounded conversational interaction.
- AI must not generate unrestricted child-facing curriculum without validation and safety constraints.
- Sessions typically last 5–10 minutes, adapting to attention, performance, and signs of fatigue.
- Children can answer by voice or touch; speaking is not mandatory for every activity.
- Feedback is encouraging and corrective without shaming.

## 5. Learning memory and adaptation

Maintain the minimum useful learning profile, subject to parent controls:
- Current skill evidence and learning objectives.
- Vocabulary exposure, practice history, and mastery evidence.
- Recurring error patterns and correction history.
- Activity preferences and interaction signals that materially improve lesson selection.
- Review schedule and recommended next activities.

Distinguish exposure, completion, correctness, repeated successful performance, delayed retention, and transfer to new contexts. Game points are not a measure of language proficiency.

## 6. Assessment

Assessment is continuous and skill-oriented. Depending on age and level, cover vocabulary, listening comprehension, speaking and guided conversation, pronunciation, sentence building, phonics, and early reading/writing where age-appropriate.

The system must avoid treating a single correct answer or lucky guess as proof of mastery. ASR transcription must not be used as a substitute for validated pronunciation assessment.

## 7. Engagement and content

- A consistent primary teacher character.
- Supporting characters may appear in stories and games.
- Adventure map, missions, stories, and short games.
- Initial target: 3–5 simple games and 2–3 interactive stories.
- Rewards and badges may motivate practice, but no sibling leaderboard or competitive child ranking.
- Offline support is limited to downloaded content and simple activities; live AI conversation requires connectivity.

## 8. MVP functional scope

1. Parent OTP login and consent flow.
2. Parent account and multiple child profiles.
3. Initial placement assessment.
4. Personalized learning path.
5. Short guided lessons.
6. Foundational vocabulary and introductory phonics.
7. Listening and guided speaking activities.
8. ASR/TTS integration behind provider abstractions.
9. Non-punitive feedback.
10. A small initial set of games and stories.
11. Spaced review.
12. Parent dashboard with basic learning progress and history.
13. Time controls and parent settings.
14. Child data management, retention, and deletion controls.
15. Basic offline activities for preloaded content.

## 9. Explicitly out of scope for MVP

- School/teacher portals and live classes.
- Child social network or public profiles.
- Competitive leaderboards.
- AR/VR.
- Multiple independent primary teachers.
- Unrestricted generative content.
- Full coverage of all ages 3–12 at launch.
- Fully offline AI conversation.

## 10. Quality attributes

Privacy and safety by design; strong parent-child ownership enforcement; reliable persistence and auditability; localization-ready data and UI; Persian RTL in parent/admin surfaces; accessible touch-first child interactions; resilient non-AI activity path; observable AI usage and cost; testable provider and domain boundaries.

## 11. Success measurement

Define baseline metrics during a controlled pilot. Track activation, lesson completion, repeat use, parent engagement, learning objective progression, delayed retention, and transfer. Do not treat aspirational retention or usage percentages as proven targets until pilot data exists.

## 12. Launch risks and dependencies

Key risks include child speech recognition quality, pronunciation assessment validity, privacy and audio retention, AI provider cost and availability, network resilience, and applicable child privacy requirements. Legal requirements must be assessed for each launch jurisdiction.
