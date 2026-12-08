# Stateful recovery and retry

Use through `ewf-design` to define consequential recovery behaviour, through `ewf-testing` to verify it, or through `ewf-diagnosis` and `ewf-change-review` when partial completion or repetition is implicated. A successful uninterrupted run does not establish recovery.

## Establish effects, identity and ownership

Inspect the operation's public entry point, durable writes, external effects, transaction boundaries and completion signals. Define which input identifies the same logical operation and how a repeated identity with different contents is handled. Distinguish an acknowledgement lost after success from an effect that never happened.

State how the next invocation recognises not-started, partially completed, completed and concurrently owned work. Account for stale ownership using the actual ownership protocol and evidence, not age or a directory name alone. Keep progress records tied to the durable effects they claim. Preserve the accepted user-visible result and original error information.

Identify where atomicity really holds. For irreversible external effects, establish the provider's supported deduplication or a bounded reconciliation/compensation procedure, including its limits. A local completion flag cannot prove an external action happened exactly once. Report uncertainty instead of promising an unsupported guarantee.

## Exercise the interruption boundaries

Use isolated data and controlled fault injection within current authority. For each consequential durable step, select representative interruption points before its effect, after the effect but before progress/acknowledgement, and during restart/reconciliation. Reinvoke the same logical operation and inspect externally visible results, durable records and progress state together.

Include a second invocation after success, relevant concurrent invocations, and a failure in recovery itself where the contract depends on it. Vary only the failure condition needed by the question. Check convergence to the accepted state or an explicit safe manual recovery path; retries must not silently lose work, multiply effects or erase the evidence of the first failure.

For example, an upload accepted by storage before a receipt is saved must be reconciled on retry against the same logical upload. Testing only failure before upload misses the uncertain-success boundary. A fake provider establishes only its assumed deduplication semantics; use a representative contract/integration check for consequential differences.

## Finish with a reusable recovery account

Record the operation identity, effects/ownership contract, interruption cases actually exercised, observed recovery and residual limits. Keep regression checks and reproducible synthetic fault inputs with the project's existing tests/harness. Promote enduring recovery limits to the owning contract/operational guidance through `ewf-knowledge`.

Separate designed cases, observed executions and unsupported external assumptions. A written restart matrix, passing happy path or single run with no duplicate does not establish all interleavings. Use [formal models](formal-models.md) only when the state/concurrency risk warrants stronger bounded analysis.
