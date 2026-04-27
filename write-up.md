# Write-up: Daily Reflection Tree Design

## 1) Why these questions

I designed the questions to surface behavior first, then interpretation. Instead of asking abstract items like "Are you internally motivated?", each question asks for a concrete response pattern from the day ("what was your first instinct?", "what did you do next?"). This makes options easier to choose honestly at 7pm when users are tired.

For each axis, the first question establishes orientation quickly and the second question deepens it:
- Axis 1 (Locus): perception of day -> reaction under difficulty/control.
- Axis 2 (Orientation): giving vs expecting in one interaction -> motivation or response pattern.
- Axis 3 (Radius): who comes to mind first -> what would widen or narrow impact.

Each option was written to be plausible, not caricatured. Every question includes at least one non-ideal but realistic option so users can respond without feeling forced into "good behavior" answers.

## 2) Branching logic and trade-offs

I used a hybrid branching strategy:
1. **Early direct routing** from immediate answer (decision nodes `A1_D1`, `A2_D1`, `A3_D1`) to keep the conversation responsive.
2. **Later dominant-signal routing** (`A1_D2`, `A2_D2`, `A3_D2`) to reflect cumulative pattern rather than a single answer.

This balances determinism and nuance. Single-answer branching alone is too brittle; pure aggregate scoring feels generic. The hybrid approach gives tailored flow while remaining auditable and simple.

Trade-offs:
- I kept axis depth to two question layers each to maintain usability; deeper branching could increase precision but risks fatigue.
- I used balanced-state reflections for ties rather than forcing a binary classification; this preserves non-moralizing tone.
- Signals are additive and transparent (no hidden weights). This improves trust but limits subtle weighting of some options.

## 3) Psychological grounding

The tree is informed by:
- Rotter (Locus of Control): internal vs external framing of outcomes.
- Dweck (Growth Mindset): options that encode adaptive response and learnability.
- Campbell et al. (Psychological Entitlement): expectation-centric interpretation patterns.
- Organ (Organizational Citizenship Behavior): discretionary contribution behaviors.
- Maslow (Self-Transcendence) and perspective-taking literature (e.g., Batson): expansion from self frame to team/customer frame.

Design implication: reflections reframe toward agency, contribution, and wider concern without shame language. The tone assumes behavior is changeable and tomorrow offers a new experiment.

## 4) Guardrails against AI hallucination during development

I used AI as a drafting and critique tool, but enforced deterministic constraints manually:
- No runtime AI calls; all outputs are from static tree data + string interpolation.
- Every question has fixed options only (no free text classification).
- Every option maps to explicit next node.
- Decision rules are inspectable in plain JSON.
- Signals are transparent string tags (`axis:pole`) with deterministic tally logic.

I reviewed and edited drafted questions to avoid overconfident psychological claims and removed any options that felt leading or vague.

## 5) What I would improve with more time

1. Add localized language variants while preserving the same structure.
2. Add branch-level telemetry (drop-off by node, option distribution) for design iteration.
3. Build a lightweight web UI with the same tree file as source-of-truth.
4. Add a separate "micro-action" node that commits one tiny next-day behavior and checks recall next session.
