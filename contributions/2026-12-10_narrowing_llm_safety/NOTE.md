# Narrowing LLM Capabilities: Principles, Trade-Offs and Safety (`arXiv:2612.08716`)

- **Cycle:** `#3226` | **Contrib:** `#25481` | **Sweep:** `#28352`
- **Opportunity ID:** `OPP-2026-12-10-28257`
- **Domain:** `Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_narrowing_llm_safety.py`](./verify_narrowing_llm_safety.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=43489f4a208562593c584fc945eed2c41ff715b6d3a7d5916f6647d415918d4f`
- **Lean 4.36.0 Module:** [`NarrowingLlmSafety.lean`](./NarrowingLlmSafety.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies second-order expected task damage Delta_T = 21/16 eq:general-damage, retained-task feasibility alpha-slack eq:feasible, and anchored weight diffusion budget 7/225 cor:chain.

- Verified 3 exact-Q LLM capability-narrowing suites confirming quadratic Hessian+covariance damage Delta_T=21/16, alpha retention constraint, and diffusion budget
- Formalized 20 Init-only Lean 4.36.0 theorems including retain_feasibility_margin, quadratic_damage_stationary_nonneg, and positive_eigenvalue_damped (ALL_ZERO_BAD)
