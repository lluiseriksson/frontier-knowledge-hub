# Directional Rank Conditions and Multiplier-Independent Second-Order Optimality in Nonlinear Programming (`arXiv:2612.11373`)

- **Cycle:** `#1843` | **Contrib:** `#18354` | **Sweep:** `#19850`
- **Opportunity ID:** `OPP-2026-12-08-19880`
- **Domain:** `Nonlinear Optimization & Constraint Qualifications (math.OC)`
- **Python Verifier (`-W error`):** [`verify_directional_rank_second_order_nlp.py`](./verify_directional_rank_second_order_nlp.py) — `CHECKS=21`, `OVERALL: ALL PASS`, `CERT_SHA256=18da34e7d4ec811918c22388c2cd23220f12e4216c7ce161d799f01f81c4e78d`
- **Lean 4.36.0 Module:** [`lean/DirectionalRankSecondOrderNlp.lean`](./lean/DirectionalRankSecondOrderNlp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves second-order Lagrangian invariance d^T (sum alpha_i H_i + sum beta_j G_j) d = 0 along critical directions under C-CRSC and MFCQ-reducibility equivalence.

- Verified exact Q C-CRSC multiplier cancellation along parabolic level-curve examples, 2nd-order chain rule identities, and strict SSOC quadratic positivity
- Formalized 20 Init-only Lean 4.36.0 theorems for C-CRSC Hessian vanishing, KKT gradient balance symmetry, and SSOC quadratic definiteness (ALL_ZERO_BAD)
