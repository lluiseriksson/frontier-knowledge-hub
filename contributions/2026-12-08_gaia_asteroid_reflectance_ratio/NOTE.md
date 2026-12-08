# Bright stars and icy mirrors redden Gaia DR4 asteroid spectra (`arXiv:2612.11155`)

- **Cycle:** `#2268` | **Contrib:** `#19204` | **Sweep:** `#21165`
- **Opportunity ID:** `OPP-2026-12-08-21195`
- **Domain:** `Planetary Spectroscopy & Gaia DR4 Mirror Calibration (astro-ph.EP)`
- **Python Verifier (`-W error`):** [`verify_gaia_asteroid_reflectance_ratio.py`](./verify_gaia_asteroid_reflectance_ratio.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b4b832df716a7b1be0c82bea60a51a8ea3cb9ddf988d0191085e7cb5b87c1dce`
- **Lean 4.36.0 Module:** [`lean/GaiaAsteroidReflectanceRatio.lean`](./lean/GaiaAsteroidReflectanceRatio.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies asteroid reflectance solar-analog calibration f_ast/f_sa = R * T_ast/T_sa, icy-mirror reddening bias separation, and spectral slope additivity.

- Verified 3 exact-Q Gaia DR4 icy-mirror transmission ratios confirming signed reddening-vs-blueing bias and neutral calibration recovery
- Formalized 20 Init-only Lean 4.36.0 theorems including obsFluxDiff_factored, obsFluxDiff_nonneg_redden, and redSlope_add (ALL_ZERO_BAD)
