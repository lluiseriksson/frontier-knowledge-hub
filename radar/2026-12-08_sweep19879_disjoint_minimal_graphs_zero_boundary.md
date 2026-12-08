# Sweep #19879 — Disjoint minimal graphs with zero boundary values (`arXiv:2612.11276`, Cycle #1872)

- **Date:** 2026-12-08
- **Paper:** *Disjoint minimal graphs with zero boundary values*, `arXiv:2612.11276` (`Minimal Surfaces & Geometric PDEs (math.DG)`)
- **Contribution:** [#18383 — `contributions/2026-12-08_disjoint_minimal_graphs_zero_boundary/NOTE.md`](../contributions/2026-12-08_disjoint_minimal_graphs_zero_boundary/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19909` | **Verifier SHA-256:** `59a6ce7997e70a83fe1c22e4aefb38cc38c89b68de4218c3e0960d8f0e4ff53b`
- **Verification:** **CLEAN PASS** — `python -W error verify_disjoint_minimal_graphs_zero_boundary.py` -> `CHECKS=41`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DisjointMinimalGraphsZeroBoundary.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q catenoid-slope Pythagorean identity 1 + |Du|^2 = nu^{-2}, u^2(-K_g)(1+|Du|^2) <= 1, convex potential midpoint bounds, and affine Rayleigh slope decay
- Formalized 20 Init-only Lean 4.36.0 theorems for domain cardinality caps (<= 2 and <= 1), conformal Pythagorean normals, and Rayleigh monotonicity (ALL_ZERO_BAD)
