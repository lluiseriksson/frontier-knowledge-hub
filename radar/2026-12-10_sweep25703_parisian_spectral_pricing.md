# Sweep #25703 — Spectral pricing of Parisian options under piecewise-constant local volatility (`arXiv:2612.09863`, Cycle #2802)

- **Date:** 2026-12-10
- **Paper:** *Spectral pricing of Parisian options under piecewise-constant local volatility*, `arXiv:2612.09863` (`Quantitative Finance & Stochastic Analysis, Parisian Options Spectral Pricing (q-fin.PR, math.PR)`)
- **Contribution:** [#23192 — `contributions/2026-12-10_parisian_spectral_pricing/NOTE.md`](../contributions/2026-12-10_parisian_spectral_pricing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25608` | **Verifier SHA-256:** `321c1a3231993fbd5c77f346d3360b22b40b11ca8d8ad2010d763a8949f461b1`
- **Verification:** **CLEAN PASS** — `python -W error verify_parisian_pricing.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ParisianSpectralPricing.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering cumulative vs continuous Parisian price ordering, exact Schur complement resolvent elimination, and unit-determinant layer transfer
- Formalized 20 Init-only Lean 4.36.0 theorems including run_le_cum_implies_threshold, scaledLayerDet_eq, and schur_1d_elimination (ALL_ZERO_BAD)
