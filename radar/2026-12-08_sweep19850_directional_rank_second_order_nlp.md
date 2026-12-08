# Sweep #19850 — Directional Rank Conditions and Multiplier-Independent Second-Order Optimality in Nonlinear Programming (`arXiv:2612.11373`, Cycle #1843)

- **Date:** 2026-12-08
- **Paper:** *Directional Rank Conditions and Multiplier-Independent Second-Order Optimality in Nonlinear Programming*, `arXiv:2612.11373` (`Nonlinear Optimization & Constraint Qualifications (math.OC)`)
- **Contribution:** [#18354 — `contributions/2026-12-08_directional_rank_second_order_nlp/NOTE.md`](../contributions/2026-12-08_directional_rank_second_order_nlp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19880` | **Verifier SHA-256:** `18da34e7d4ec811918c22388c2cd23220f12e4216c7ce161d799f01f81c4e78d`
- **Verification:** **CLEAN PASS** — `python -W error verify_directional_rank_second_order_nlp.py` -> `CHECKS=21`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DirectionalRankSecondOrderNlp.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q C-CRSC multiplier cancellation along parabolic level-curve examples, 2nd-order chain rule identities, and strict SSOC quadratic positivity
- Formalized 20 Init-only Lean 4.36.0 theorems for C-CRSC Hessian vanishing, KKT gradient balance symmetry, and SSOC quadratic definiteness (ALL_ZERO_BAD)
