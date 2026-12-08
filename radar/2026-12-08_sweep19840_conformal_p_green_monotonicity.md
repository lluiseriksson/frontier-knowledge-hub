# Sweep #19840 — Monotonicity Formulas for Conformal p-Green Functions on Riemannian Manifolds with Positive Ricci Curvature (`arXiv:2612.11390`, Cycle #1833)

- **Date:** 2026-12-08
- **Paper:** *Monotonicity Formulas for Conformal p-Green Functions on Riemannian Manifolds with Positive Ricci Curvature*, `arXiv:2612.11390` (`Geometric Analysis & Nonlinear PDEs (math.DG, math.AP)`)
- **Contribution:** [#18344 — `contributions/2026-12-08_conformal_p_green_monotonicity/NOTE.md`](../contributions/2026-12-08_conformal_p_green_monotonicity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19870` | **Verifier SHA-256:** `56d6f2d3200d484f8d4d61233f640d158b5923c42d68b200e895c7951cad495d`
- **Verification:** **CLEAN PASS** — `python -W error verify_conformal_p_green_monotonicity.py` -> `CHECKS=32`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ConformalPGreenMonotonicity.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q rational stereographic circle identity (2t/(1+t^2))^2 + ((1-t^2)/(1+t^2))^2 = 1, Taylor sin bounds, and monotonicity threshold beta >= (n-p)/(n-1)
- Formalized 20 Init-only Lean 4.36.0 theorems for algebraic rational Pythagorean normalization, critical beta monotonicity in p, and curvature positivity (ALL_ZERO_BAD)
