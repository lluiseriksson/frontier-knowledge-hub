# Spectral pricing of Parisian options under piecewise-constant local volatility (`arXiv:2612.09863`)

- **Cycle:** `#2802` | **Contrib:** `#23192` | **Sweep:** `#25703`
- **Opportunity ID:** `OPP-2026-12-10-25608`
- **Domain:** `Quantitative Finance & Stochastic Analysis, Parisian Options Spectral Pricing (q-fin.PR, math.PR)`
- **Python Verifier (`-W error`):** [`verify_parisian_pricing.py`](./verify_parisian_pricing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=321c1a3231993fbd5c77f346d3360b22b40b11ca8d8ad2010d763a8949f461b1`
- **Lean 4.36.0 Module:** [`lean/ParisianSpectralPricing.lean`](./lean/ParisianSpectralPricing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Parisian dominance 0 <= V_cum (19/20) <= V_con (38/25) <= V_D (133/50), 2x2 Chebyshev Schur reduction (det=11), and 3-layer transfer det=1.

- Verified 3 exact-Q suites covering cumulative vs continuous Parisian price ordering, exact Schur complement resolvent elimination, and unit-determinant layer transfer
- Formalized 20 Init-only Lean 4.36.0 theorems including run_le_cum_implies_threshold, scaledLayerDet_eq, and schur_1d_elimination (ALL_ZERO_BAD)
