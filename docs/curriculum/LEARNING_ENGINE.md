# Curriculum and Learning Engine Baseline

## Curriculum ownership

Learning objectives, progression constraints, age suitability, and required evidence are defined and reviewed by curriculum specialists. AI may personalize activity selection and pace within those constraints.

## Initial learning strands

- Foundational vocabulary and semantic categories.
- Listening comprehension.
- Speaking and simple guided interaction.
- Phonics and sound-letter correspondence.
- Sentence patterns and early sentence construction.
- Early literacy introduced only when appropriate for age and readiness.

The initial machine-readable objective set is in `curriculum/seed/initial_objectives.json`. It is a starter curriculum seed, not a complete or expert-validated course. Load it after migrations using `python scripts/seed_curriculum.py`.

## Evidence model

Track separate events for:
1. Content presented.
2. Activity completed.
3. Response correctness.
4. Successful performance across repeated attempts.
5. Delayed recall after a review interval.
6. Transfer to a new example or context.

Do not infer mastery from completion, points, or one successful attempt.

The initial mastery gate requires at least three server-evaluated repeated-success events, one delayed-recall pass, and one transfer pass. These are transparent engineering thresholds for an initial pilot, not a validated psychometric standard. They should be evaluated and calibrated with learning specialists and pilot data before they are used for proficiency claims.

## Adaptation inputs

Potential signals include objective-level evidence, error recurrence, elapsed time since practice, response latency in context, activity modality preference, and parent-configured constraints. Sensitive behavioural profiling is out of scope.

## Review scheduling

The first review intervals are deterministic and configurable: 1, 3, 7, 14, and 30 days after successive successful review events. Incorrect or failed recall/transfer evidence resets the interval to one day. This is an initial product rule for testing, not a claim that the schedule is scientifically optimal.

## Trust boundary

`record_learning_evidence` is an internal server-side service. Client applications must not be allowed to submit trusted `repeated_success`, `delayed_recall_pass`, or `transfer_pass` events directly. An activity/evaluation service must verify the response and context before recording those event types.
