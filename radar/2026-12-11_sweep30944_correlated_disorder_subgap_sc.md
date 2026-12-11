# Sweep #30944 — Correlated disorder as the microscopic mechanism of subgap absorption in superconductors (`arXiv:2612.17134`, Cycle #3593)

- **Date:** 2026-12-11
- **Paper:** *Correlated disorder as the microscopic mechanism of subgap absorption in superconductors*, `arXiv:2612.17134` (`Superconductivity (cond-mat.supr-con)`)
- **Contribution:** [#27708 — `contributions/2026-12-11_correlated_disorder_subgap_sc/NOTE.md`](../contributions/2026-12-11_correlated_disorder_subgap_sc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30404` | **Verifier SHA-256:** `3f7cdbd971e7b00347bdc1923c0e0e9d1346571bbfb9e74a60fac4cbc9b82893`
- **Verification:** **CLEAN PASS** — `python -W error verify_correlated_disorder_subgap_sc.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CorrelatedDisorderSubgapSc.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q superconductivity suites confirming two-fluid product invariance, quartic polynomial factorization, and Mattis-Bardeen 2*Delta vs subgap regimes
- Formalized 20 Init-only Lean 4.36.0 theorems including two_fluid_quartic_factorization, plasma_london_product_invariance, and subgap_frequency_below_two_delta (ALL_ZERO_BAD)
