# Frontend review

Use from `ewf-design` or `ewf-change-review` for material accessibility, interaction or rendering concerns. Apply the project's design system and actual framework/version; this is conditional review depth, not a universal visual style or prescribed stack.

Check the changed user journey at representative viewport/input conditions. Inspect semantic structure, accessible names, keyboard navigation/focus, form labels and error recovery, contrast/readability, reduced-motion behaviour and loading/empty/failure states where affected. Prefer observable user outcomes to a screenshot's appearance alone. Use actual browser/accessibility evidence when available and label static inspection limits.

For rendering/performance, trace user-visible work through data dependencies and server/client boundaries. Consider avoidable waterfalls, unnecessary shipped code, repeated computation and state updates only where evidence supports the concern. Preserve state ownership, fresh values and request/user isolation when introducing memoisation or caches. Apply [measurement](measurement.md) to speed claims and [security contracts](security-contracts.md) to isolation-sensitive changes.

Verify the documented framework API exists and has the required semantics in the deployed version. A best-practice rule, copied sample or lint pass cannot override accepted behaviour. Check edge inputs and interaction state before replacing an algorithm with a faster-looking one.

Finish with concrete affected users/states, reproducible findings, checks performed and material untested conditions. Keep project-specific visual direction in its existing specialist owner; do not import every frontend optimisation into routine non-frontend work.
