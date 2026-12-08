# Measurement and performance claims

Use from `ewf-diagnosis` for performance investigations and from `ewf-change-review` for consequential speed, cost, caching or concurrency claims. Static correctness/security review remains valid without production observability.

## Establish what was measured

Name the question, workload, success condition and completion boundary. Confirm the actual application/runtime version, artefact, project/account, environment and measurement window where relevant. Keep failed queries, unavailable access, empty results and data never collected distinct. Empty traffic data alone cannot prove a feature is disabled.

Compare equivalent useful work: representative inputs, accepted outputs, errors/rejections, configuration, tuning, cache state and external conditions. Force lazy/deferred work to the completion point relevant to the claim. A faster import that skips records or a timer ending before background completion fails this comparison.

Use a baseline and repeated comparable observations, preferably paired where conditions vary. Report spread and material noise; no fixed sample count guarantees confidence. Distinguish local timing from end-to-end effect and identify the limiting resource when needed to explain a surprising result. Profile or instrument only to answer a bounded question.

## Interpret the signal before tuning

Separate active CPU, I/O waiting, startup, first useful response, intentional streaming and orchestration wall time. Error-dominated traffic or a deployment regression may need diagnosis rather than caching. Consider affected users and meaningful traffic before ranking an optimisation. Cold paths may still contain correctness or security defects.

Trace a recommendation from the observation to inspected code and applicable runtime semantics. A documentation URL or version allow-list is a starting check, not proof that its contents support the recommendation. Distinguish observed baseline, inferred cause, projected improvement and measured post-change result. Assumed savings remain assumptions even when expressed as a broad magnitude.

## Preserve behaviour

Before reordering work, identify dependencies, authorisation/ownership checks, cancellation and partial-failure semantics. Protected data access must remain behind its guard unless the lookup enforces the same predicate itself. Overlapping CPU-bound work is not automatically a latency improvement; establish what can actually overlap.

For caching, establish mechanism, scope/key, viewer/tenant isolation, freshness, invalidation and error/not-found behaviour. A shared cache must not mix private responses. Preserve accepted state and output semantics, including duplicate identifiers, empty values and first-versus-last-match behaviour when these are valid inputs. Moving a side effect after the response also requires a durability/recovery contract.

## Finish with bounded evidence

Re-run relevant behavioural checks and the comparable workload after an authorised change. Report baseline/candidate outcomes, observation counts/variation, affected boundary, user-visible impact and unmeasured claims. Explain material candidates not investigated or rejected. Report checkable-claim coverage as well as pass rate: verified trivial claims cannot offset an unsupported consequential recommendation.
