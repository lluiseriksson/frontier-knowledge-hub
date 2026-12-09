# GloSAR-CDC: A Global-Scale Benchmark for Bi-Temporal SAR Change Detection and Change Captioning (`arXiv:2612.11056`)

- **Cycle:** `#2301` | **Contrib:** `#19647` | **Sweep:** `#21643`
- **Opportunity ID:** `OPP-2026-12-09-21673`
- **Domain:** `Bi-Temporal SAR Change Detection & Spectral Ratios (eess.IV)`
- **Python Verifier (`-W error`):** [`verify_glosar_spectral_change_ratio.py`](./verify_glosar_spectral_change_ratio.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=32743f3e0ae3e0104a4f1e39499e428da917069be44f2e82bb06cbe267841294`
- **Lean 4.36.0 Module:** [`lean/GlosarSpectralChangeRatio.lean`](./lean/GlosarSpectralChangeRatio.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies normalized relative spectral change ratio S_rel = |S1 - S2|/(|S1| + |S2| + eps) in [0, 1) with exact margin (a + b + eps) - (b - a) = 2*a + eps >= eps.

- Verified 3 exact-Q bi-temporal SAR spectral change ratios confirming symmetry and strict sub-unit bound
- Formalized 20 Init-only Lean 4.36.0 theorems including sarSlack_eq, sarNum_lt_sarDen, and sarNum_add_chain (ALL_ZERO_BAD)
