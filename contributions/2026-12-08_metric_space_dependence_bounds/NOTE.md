# Directional Dependence in Metric Spaces: Measuring Strength and Quantifying Uncertainty (`arXiv:2612.11143`)

- **Cycle:** `#2265` | **Contrib:** `#19201` | **Sweep:** `#21162`
- **Opportunity ID:** `OPP-2026-12-08-21192`
- **Domain:** `Metric-Space Directional Dependence & Bessel Variance (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_metric_space_dependence_bounds.py`](./verify_metric_space_dependence_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ab753f2ed637cf7664841455c169dcc1bd54e2551e10377fa63ebc08075b7c02`
- **Lean 4.36.0 Module:** [`lean/MetricSpaceDependenceBounds.lean`](./lean/MetricSpaceDependenceBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies metric-space dependence denominator variance k*(n - k) >= 0, sharp 4*k*(n - k) <= n^2 upper envelope, and normalized bounds 0 <= xi <= 1.

- Verified 3 exact-Q metric-ball rank-indicator tensors confirming exact D_n variance ceilings and normalized xi_hat in [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including indVarNum_quad_max, indVarNum_le_quarter, and depNum_conservation (ALL_ZERO_BAD)
