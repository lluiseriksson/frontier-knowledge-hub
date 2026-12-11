# Correlated disorder as the microscopic mechanism of subgap absorption in superconductors (`arXiv:2612.17134`)

- **Cycle:** `#3593` | **Contrib:** `#27708` | **Sweep:** `#30944`
- **Opportunity ID:** `OPP-2026-12-11-30404`
- **Domain:** `Superconductivity (cond-mat.supr-con)`
- **Python Verifier (`-W error`):** [`verify_correlated_disorder_subgap_sc.py`](./verify_correlated_disorder_subgap_sc.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3f7cdbd971e7b00347bdc1923c0e0e9d1346571bbfb9e74a60fac4cbc9b82893`
- **Lean 4.36.0 Module:** [`CorrelatedDisorderSubgapSc.lean`](./CorrelatedDisorderSubgapSc.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies two-fluid plasma/London superconducting electrodynamics & correlated disorder thresholds (eq:S1, eq:S2): exact temperature invariance (nu_pl(T)*lam_L(T))^2 = (nu_pl(0)*lam_L(0))^2 via 1 - t^4 = (1-t)(1+t)(1+t^2), and subgap puddle condition l_corr > xi_0.

- Verified 3 exact-Q superconductivity suites confirming two-fluid product invariance, quartic polynomial factorization, and Mattis-Bardeen 2*Delta vs subgap regimes
- Formalized 20 Init-only Lean 4.36.0 theorems including two_fluid_quartic_factorization, plasma_london_product_invariance, and subgap_frequency_below_two_delta (ALL_ZERO_BAD)
