# Sweep #25192 — Nonstationary Entire Solutions of the Diffusive Hamilton-Jacobi Equation in a Half-Space (`arXiv:2612.09992`, Cycle #2736)

- **Date:** 2026-12-09
- **Paper:** *Nonstationary Entire Solutions of the Diffusive Hamilton-Jacobi Equation in a Half-Space*, `arXiv:2612.09992` (`Analysis of PDEs, Diffusive Hamilton-Jacobi Entire Solutions (math.AP)`)
- **Contribution:** [#22756 — `contributions/2026-12-09_diffusive_hj_halfspace_entire/NOTE.md`](../contributions/2026-12-09_diffusive_hj_halfspace_entire/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25097` | **Verifier SHA-256:** `28fb3aa090b6751d49ac3d8efa01d40e035d267caeb4e5411bd29132911f869a`
- **Verification:** **CLEAN PASS** — `python -W error verify_diffusive_hj_halfspace.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiffusiveHJHalfspaceEntire.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over Cole-Hopf log-sinh identities on Pythagorean cosh/sinh triples, 6 scaling exponents, and 4 growth-envelope nodes
- Formalized 20 Init-only Lean 4.36.0 theorems including hjTimeExpNum_eq_gradBalance, coleHopf_exact_cancellation, and subcritical_alpha_num_pos (ALL_ZERO_BAD)
