# Small Steps or Many Trees? An Exact Theory of Boosting in High Dimensions (`arXiv:2612.10720`)

- **Cycle:** `#2460` | **Contrib:** `#20965` | **Sweep:** `#23136`
- **Opportunity ID:** `OPP-2026-12-09-22662`
- **Domain:** `High-Dimensional Boosting Spectral Filters & Oracle SNR (stat.ML, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_boosting_spectral_filter.py`](./verify_boosting_spectral_filter.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=83843682af50d67958f2032645a78113dd6af35932d5aca0f97b1e5f32e692aa`
- **Lean 4.36.0 Module:** [`lean/BoostingSpectralFilter.lean`](./lean/BoostingSpectralFilter.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact boosting spectral filter telescoping (1-q^t)/s, monotone contraction envelope, and oracle Cauchy-Schwarz SNR Lagrange defect.

- Verified 3 exact-Q boosting filter telescoping, monotone step saturation, and Rayleigh SNR Cauchy-Schwarz checks
- Formalized 20 Init-only Lean 4.36.0 theorems including geom_sum_three_factor, oracle_cs_two_identity, and oracle_cs_two_equality (ALL_ZERO_BAD)
