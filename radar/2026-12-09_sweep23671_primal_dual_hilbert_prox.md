# Sweep #23671 — An adaptive primal--dual algorithm with an application to distributed convex optimisation (`arXiv:2612.10517`, Cycle #2550)

- **Date:** 2026-12-09
- **Paper:** *An adaptive primal--dual algorithm with an application to distributed convex optimisation*, `arXiv:2612.10517` (`Distributed Convex Optimization, Proximal Maps & Hilbert Identities (math.OC)`)
- **Contribution:** [#21440 — `contributions/2026-12-09_primal_dual_hilbert_prox/NOTE.md`](../contributions/2026-12-09_primal_dual_hilbert_prox/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23576` | **Verifier SHA-256:** `fccc08a945907301f4344ef7c72202f7ce5f86603fbac9993cf7440a4f027359`
- **Verification:** **CLEAN PASS** — `python -W error verify_primal_dual_hilbert_prox.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PrimalDualHilbertProx.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Hilbert three-point cosine law, quadratic proximal inequality, and strong-convexity norm identity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cosine_three_point_1d, hilbert_diff_sq_symm, and prox_gap_nonneg (ALL_ZERO_BAD)
