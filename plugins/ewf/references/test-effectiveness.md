# Test effectiveness

Use from `ewf-testing` when a large input space, repeated defect or suspected weak coverage warrants property generation, mutation testing or fuzzing. Select a method that answers the observed gap; no universal coverage score or mandatory stack applies.

## Properties and generated inputs

Derive the property from the accepted contract or an independently justified model. Choose generators that reach meaningful valid and invalid cases, boundary sizes, duplicates, state transitions and failure conditions where relevant. Check assumptions and filters for vacuous success; record excluded domains. A round trip can pass when both directions share the same mistake, so add independent observations where needed.

On failure, retain the seed/environment and minimise the input while preserving its causal behaviour. Classify whether the property is wrong, the contract is ambiguous, the harness is invalid or the product is defective. Reopen acceptance through its owner rather than modifying the property merely to obtain a pass. Before/after refactoring comparisons need separately identified baseline behaviour; observing the same mutated object twice proves little.

## Mutations and negative controls

Apply a representative change in an isolated fixture or disposable checkout. Verify the intended mutation exists and the relevant test actually executes. Distinguish detected faults, genuine survivors, equivalent changes, unresolved cases, timeouts and tool/harness failures. A survivor suggests a test-sensitivity gap; it does not prove the unchanged product contains that fault.

Inspect whether the mutation is reachable and whether the existing oracle should detect its effect. Preserve useful unique coverage when strengthening a test. A score may help target investigation but cannot establish correctness or justify removing difficult tests. Label a synthetic negative control separately from reproduction of the original bug.

## Fuzzing and harness validity

Exercise the real implementation through an appropriate public or parsing boundary. Verify meaningful system coverage rather than only input parsing in the harness. Reset state/resources between cases, control nondeterminism where feasible, and distinguish harness crashes from product failures. Preserve representative corpus inputs, minimal failures, configuration and replay instructions in an authorised safe location.

Harness code must obey its language's bounds, alignment and lifetime rules; a raw input cast or empty-container access can create a false finding. Review new dependencies/helpers before execution under current authority. Do not automatically install a fuzzer or run unbounded resource-intensive campaigns.

## Finish

Report the property/contract, exercised domain and boundary, actual execution and sensitivity evidence, triaged failures, exclusions and retained regressions. Route a demonstrated defect through `ewf-diagnosis` and a testability/design constraint through `ewf-architecture`. For high-consequence state protocols, consider [formal models](formal-models.md) only when a bounded model can answer the question.
