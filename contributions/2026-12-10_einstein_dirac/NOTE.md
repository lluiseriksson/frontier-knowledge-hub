# Nonlinear Stability of Self-Gravitating Massive Dirac Fields in the Near-Minkowski Regime (`arXiv:2612.09084`)

- **Cycle:** `#3081` | **Contrib:** `#24971` | **Sweep:** `#27762`
- **Opportunity ID:** `OPP-2026-12-10-27667`
- **Domain:** `General Relativity & Analysis of PDEs (gr-qc; math.AP)`
- **Python Verifier (`-W error`):** [`verify_einstein_dirac.py`](./verify_einstein_dirac.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c7dce55b384681dec222c95f491731c6976ba26b1ef26e2ff36f6661a05ec68b`
- **Lean 4.36.0 Module:** [`EinsteinDiracStability.lean`](./EinsteinDiracStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 4D Einstein tensor trace tr(G) = -R eq:field, hyperboloidal radial bracket identities r_E - r_H = 1 and r_E^2 - r_H^2 = s^2, and weight hierarchy 1/2 < kappa < 3/4 < mu < 9/10 th:stability.

- Verified 3 exact-Q relativity suites confirming Minkowski trace-reversal tr(G) = -R, real symmetric Dirac stress tensor component, and metric decay bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including einstein_trace_identity_4d, hyperboloidal_radii_diff_sq, and causality_cone_ratio_bound (ALL_ZERO_BAD)
