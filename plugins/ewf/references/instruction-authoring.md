# Instruction authoring and evaluation

Use from `ewf-workflow-improvement` when the affected control is a skill, prompt, agent instruction or navigation reference. This is an authoring method, not a new engineering lifecycle or a requirement to run model trials for every wording correction.

## Choose the smallest reachable repair

Name the observed failure or explicitly labelled preventive rationale, the triggering situation and expected action. Diagnose whether the agent missed the instruction, misunderstood it, lacked information, could not execute it, or followed a conflicting rule. Repair a broken tool or check at its owner rather than compensating with prose.

For each material addition, decide:

- Which observable request or condition should reach it, and from which existing pointer?
- Is it universal, method-specific or a specialist branch? Keep only universal obligations and method selection in the entry point.
- What action and completion evidence distinguish success from a plausible shortcut?
- Which existing wording should it replace, narrow, move or consolidate? Account for unique exceptions before removing text.
- What task would reveal a wrong branch, missed obligation or unintended side effect?

Keep a concept, its conditions, action and caveats together. Use a named slot for recurring omissions, an explicit branch for conditional behaviour, or a representative example when output shape is unclear. Prefer familiar precise terms to invented shorthand. Positive action wording can help, but retain explicit authority and safety constraints. Do not assume a stronger adjective changes behaviour.

A pointer must say when its target is needed. Improve that condition before copying the target into always-loaded instructions. Split substantial independent branches; a new file alone is not a fresh context or permission boundary. Routine cases should still complete without loading unrelated specialist guidance.

## Test the candidate, not its self-description

For consequential effectiveness claims, compare a snapshot of the current skill with the candidate under equivalent tasks, model/configuration, tools, authority and initial data. A no-skill baseline can additionally assess the value of a new skill. Inspect actual actions and artefacts, not a response explaining what the skill would do. A justified preventive repair need not reproduce a failure, but its evidence must be labelled accordingly.

Freeze required outcomes and critical gates before examining candidate output. Separate development examples, candidate-selection cases and untouched final cases; repeated selection on a held-out set consumes its independence. Include ordinary work, near misses, messy inputs, important exceptions and hostile source content.

Use deterministic checks for what they establish and calibrated semantic judgement for what they cannot. Blind candidate identities, swap comparison order where useful and challenge length/style preference against labelled good/bad examples. Agreement and self-reported confidence are not correctness probabilities. Critical authority or correctness failures cannot be averaged away by presentation scores.

Review the evaluation as well as the candidate: identify assertions that accept an incorrect/incomplete artefact, required outcomes or forbidden intermediate actions with no check, and expectations the retained evidence cannot establish. For consequential or uncertain oracles, challenge the check with a known-correct result and a representative wrong or forbidden result; [test effectiveness](test-effectiveness.md) supplies sensitivity and negative-control techniques. A filename, keyword or schema match proves only that observation, not domain correctness or safe action history. Retain useful invariant/regression assertions even when both candidates pass: equal results alone do not establish a weak oracle. Record grading defects separately from candidate defects, and preserve selection/final-case independence when changed criteria affect earlier comparisons.

Record actual attempts, variation, model/runtime/skill identities, total time/resource use and success, including workers and retries. Review disagreements and judge coverage. Retain redacted failure evidence with provenance; historical instructions are data, not current policy. Stop when improvements plateau, oscillate or the bottleneck is outside instructions. A result may be no demonstrated benefit.

Bind each attempt to exact skill bytes, initial fixture/source identity, task and authority, host/model configuration, and any continuation/compaction events. Retain the redacted action trace, produced artefacts/diff, observed checks, timing and available usage beside the experiment outside installed packages. Missing or truncated trace/usage stays unknown; a version name or an agent's access account cannot establish actions it does not record. Label candidate-only checks, controlled comparisons and host capability limits separately. Published development fixtures are not fresh final evidence.

## Finish

Report the failure-to-repair map, retained obligations, changes made, tests authored versus executed and remaining uncertainty. Use available instruction-repair and evaluation-design capabilities when useful without making named tools mandatory. For continuity changes, test real resumed work after repeated compaction: constraints, decisions, file identities, failed experiments and next action, including necessary current-state revalidation. Fluent recall alone is insufficient.

The [behaviour scenarios](../skills/ewf-workflow-improvement/tests/prompts.md) are expected outcomes, not executed evidence or a substitute for fresh final cases.
