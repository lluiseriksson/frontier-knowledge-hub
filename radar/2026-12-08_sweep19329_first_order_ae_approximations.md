# Sweep #19329 — First-Order Approximations of Generalized AE-Sentences (`arXiv:2612.11608`, Cycle #1767)

- **Date:** 2026-12-08
- **Paper:** *First-Order Approximations of Generalized AE-Sentences*, `arXiv:2612.11608` (`Mathematical Logic & Universal Algebra (math.LO)`)
- **Contribution:** [#17938 — `contributions/2026-12-08_first_order_ae_approximations/NOTE.md`](../contributions/2026-12-08_first_order_ae_approximations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19359` | **Verifier SHA-256:** `28fb76c5722326ef13a6fe18f15e8a0f383cdf99e9283690ef90323ab8075c03`
- **Verification:** **CLEAN PASS** — `python -W error verify_first_order_ae_approximations.py` -> `CHECKS=11`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FirstOrderAeApproximations.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified directed PPE transitivity psi <| chi, unique limit assignment gluing on finite Z_4 relations, and intersection-property closure operators
- Formalized 20 Init-only Lean 4.36.0 theorems for PPE preorder transitivity, unique-existential monotonicity, and Z_4 cyclic assignment checks (ALL_ZERO_BAD)
