# Sweep #28352 — Narrowing LLM Capabilities: Principles, Trade-Offs and Safety (`arXiv:2612.08716`, Cycle #3226)

- **Date:** 2026-12-10
- **Paper:** *Narrowing LLM Capabilities: Principles, Trade-Offs and Safety*, `arXiv:2612.08716` (`Artificial Intelligence (cs.AI)`)
- **Contribution:** [#25481 — `contributions/2026-12-10_narrowing_llm_safety/NOTE.md`](../contributions/2026-12-10_narrowing_llm_safety/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28257` | **Verifier SHA-256:** `43489f4a208562593c584fc945eed2c41ff715b6d3a7d5916f6647d415918d4f`
- **Verification:** **CLEAN PASS** — `python -W error verify_narrowing_llm_safety.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NarrowingLlmSafety.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q LLM capability-narrowing suites confirming quadratic Hessian+covariance damage Delta_T=21/16, alpha retention constraint, and diffusion budget
- Formalized 20 Init-only Lean 4.36.0 theorems including retain_feasibility_margin, quadratic_damage_stationary_nonneg, and positive_eigenvalue_damped (ALL_ZERO_BAD)
