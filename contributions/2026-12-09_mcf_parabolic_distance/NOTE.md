# Finiteness of Connected Components of the Singular Set for Mean Curvature Flow with Cylindrical Singularities (`arXiv:2612.10428`)

- **Cycle:** `#2579` | **Contrib:** `#21469` | **Sweep:** `#23700`
- **Opportunity ID:** `OPP-2026-12-09-23605`
- **Domain:** `Geometric Flows, Mean Curvature Singularities & Parabolic Scaling (math.DG, math.AP)`
- **Python Verifier (`-W error`):** [`verify_mcf_parabolic_distance.py`](./verify_mcf_parabolic_distance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4f04c3d6bcb4b2e51a571d87bbd907bf60df9b90690bee1d19e427206ed48ce7`
- **Lean 4.36.0 Module:** [`lean/McfParabolicDistance.lean`](./lean/McfParabolicDistance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies parabolic metric scaling invariance under (lam x, lam^2 t), Huisken rescaled time monotonicity t(tau) = t0 - s(tau)^2 < t0, and d_P symmetry.

- Verified 3 exact-Q parabolic distance dilation invariance, Huisken blowup time monotonicity, and metric symmetry checks
- Formalized 20 Init-only Lean 4.36.0 theorems including rescaled_time_before_sing, parabolic_norm_nonneg, and component_sep_nonneg (ALL_ZERO_BAD)
