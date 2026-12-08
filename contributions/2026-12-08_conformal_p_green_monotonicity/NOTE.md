# Monotonicity Formulas for Conformal p-Green Functions on Riemannian Manifolds with Positive Ricci Curvature (`arXiv:2612.11390`)

- **Cycle:** `#1833` | **Contrib:** `#18344` | **Sweep:** `#19840`
- **Opportunity ID:** `OPP-2026-12-08-19870`
- **Domain:** `Geometric Analysis & Nonlinear PDEs (math.DG, math.AP)`
- **Python Verifier (`-W error`):** [`verify_conformal_p_green_monotonicity.py`](./verify_conformal_p_green_monotonicity.py) — `CHECKS=32`, `OVERALL: ALL PASS`, `CERT_SHA256=56d6f2d3200d484f8d4d61233f640d158b5923c42d68b200e895c7951cad495d`
- **Lean 4.36.0 Module:** [`lean/ConformalPGreenMonotonicity.lean`](./lean/ConformalPGreenMonotonicity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives sharp spherical gradient comparison |grad s|^2 + (k s^2)/4 <= 1, equivalent p-Green bounds, and parametric monotonicity family beta >= (n-p)/(n-1).

- Verified exact Q rational stereographic circle identity (2t/(1+t^2))^2 + ((1-t^2)/(1+t^2))^2 = 1, Taylor sin bounds, and monotonicity threshold beta >= (n-p)/(n-1)
- Formalized 20 Init-only Lean 4.36.0 theorems for algebraic rational Pythagorean normalization, critical beta monotonicity in p, and curvature positivity (ALL_ZERO_BAD)
