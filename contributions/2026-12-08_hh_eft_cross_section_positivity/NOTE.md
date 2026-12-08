# Higgs boson pair production in HEFT and SMEFT: NLO QCD cross sections as functions of Wilson coefficients (`arXiv:2612.11206`)

- **Cycle:** `#2237` | **Contrib:** `#18903` | **Sweep:** `#20689`
- **Opportunity ID:** `OPP-2026-12-08-20719`
- **Domain:** `Di-Higgs Pair Production & HEFT/SMEFT Phenomenology (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_hh_eft_cross_section_positivity.py`](./verify_hh_eft_cross_section_positivity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d3b35cc831ee7bddd3a7c4702da3b993b26701d175709f54f649940ced776d51`
- **Lean 4.36.0 Module:** [`lean/HhEftCrossSectionPositivity.lean`](./lean/HhEftCrossSectionPositivity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies di-Higgs EFT cross-section complete-square positivity 4 A_1 sigma >= 0 under 4 A_1 A_2 >= A_6^2 and chi^2 residual bounds.

- Verified 3 exact-Q Wilson-coefficient EFT points confirming quadratic completion non-negativity and exact SM chi^2 fit minima
- Formalized 20 Init-only Lean 4.36.0 theorems including sigma2c_complete_square, sigma2c_scaled_nonneg, and chi2Bin_shift (ALL_ZERO_BAD)
