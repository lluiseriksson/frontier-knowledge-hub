# Sweep #21643 — GloSAR-CDC: A Global-Scale Benchmark for Bi-Temporal SAR Change Detection and Change Captioning (`arXiv:2612.11056`, Cycle #2301)

- **Date:** 2026-12-09
- **Paper:** *GloSAR-CDC: A Global-Scale Benchmark for Bi-Temporal SAR Change Detection and Change Captioning*, `arXiv:2612.11056` (`Bi-Temporal SAR Change Detection & Spectral Ratios (eess.IV)`)
- **Contribution:** [#19647 — `contributions/2026-12-09_glosar_spectral_change_ratio/NOTE.md`](../contributions/2026-12-09_glosar_spectral_change_ratio/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21673` | **Verifier SHA-256:** `32743f3e0ae3e0104a4f1e39499e428da917069be44f2e82bb06cbe267841294`
- **Verification:** **CLEAN PASS** — `python -W error verify_glosar_spectral_change_ratio.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GlosarSpectralChangeRatio.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q bi-temporal SAR spectral change ratios confirming symmetry and strict sub-unit bound
- Formalized 20 Init-only Lean 4.36.0 theorems including sarSlack_eq, sarNum_lt_sarDen, and sarNum_add_chain (ALL_ZERO_BAD)
