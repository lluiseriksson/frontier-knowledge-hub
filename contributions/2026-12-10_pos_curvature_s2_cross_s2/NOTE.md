# Positive sectional curvature on S^2 x S^2 with a prescribed submersion (`arXiv:2612.08424`)

- **Cycle:** `#3319` | **Contrib:** `#25904` | **Sweep:** `#28890`
- **Opportunity ID:** `OPP-2026-12-10-28795`
- **Domain:** `Differential Geometry (math.DG)`
- **Python Verifier (`-W error`):** [`verify_pos_curvature_s2_cross_s2.py`](./verify_pos_curvature_s2_cross_s2.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d144192b223b37d0779f2e1d0372fb794e6dff6a06d629879953e5b62a16ada3`
- **Lean 4.36.0 Module:** [`PosCurvatureS2CrossS2.lean`](./PosCurvatureS2CrossS2.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Riemannian submersion horizontal operator C_0 = I + L L^T = 3 I_2 with dual metric pairing 18 (eq:dual-criterion, eq:horizontal-model), leading minimum curvature (eps^3/12) s^3 = 1/1500000 > 0 with Q_s > 12 (th:direct, eq:submersion), and base metric [1, 9/4].

- Verified 3 exact-Q Riemannian-geometry suites confirming horizontal operator 3*I_2, submersion deformation positivity Q_s > 12, and leading positive curvature 1/1500000
- Formalized 20 Init-only Lean 4.36.0 theorems including metric_leading_curvature_pos, oneill_tensor_boost, and horizontal_lift_symm (ALL_ZERO_BAD)
