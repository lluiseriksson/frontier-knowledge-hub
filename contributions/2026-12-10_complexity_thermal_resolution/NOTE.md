# Rise and fall of complexity at thermal resolution (`arXiv:2612.09425`)

- **Cycle:** `#2963` | **Contrib:** `#24108` | **Sweep:** `#26754`
- **Opportunity ID:** `OPP-2026-12-10-26659`
- **Domain:** `Statistical Mechanics & Rate-Distortion Theory (cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_complexity_thermal_res.py`](./verify_complexity_thermal_res.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d3b99ecf0d7f43aede574f5e8257da794e8c8ac1a04295d1a12c0565c07da42a`
- **Lean 4.36.0 Module:** [`ComplexityThermalResolution.lean`](./ComplexityThermalResolution.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies reverse waterfilling spectrum monotonicity eq:wf, weighted Euclidean thermal distortion S-eq:dist, and Kolmogorov-Shannon complexity hierarchy E[K] >= H >= C S-prop:basic.

- Verified 3 exact-Q suites covering rational reverse waterfilling levels, thermal distortion sums, and multi-mode complexity scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including min_monotone_waterlevel, weighted_distortion_nonneg_two, and entropy_complexity_slack (ALL_ZERO_BAD)
