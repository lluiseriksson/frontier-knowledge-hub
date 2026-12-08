# Sweep #20689 — Higgs boson pair production in HEFT and SMEFT: NLO QCD cross sections as functions of Wilson coefficients (`arXiv:2612.11206`, Cycle #2237)

- **Date:** 2026-12-08
- **Paper:** *Higgs boson pair production in HEFT and SMEFT: NLO QCD cross sections as functions of Wilson coefficients*, `arXiv:2612.11206` (`Di-Higgs Pair Production & HEFT/SMEFT Phenomenology (hep-ph)`)
- **Contribution:** [#18903 — `contributions/2026-12-08_hh_eft_cross_section_positivity/NOTE.md`](../contributions/2026-12-08_hh_eft_cross_section_positivity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20719` | **Verifier SHA-256:** `d3b35cc831ee7bddd3a7c4702da3b993b26701d175709f54f649940ced776d51`
- **Verification:** **CLEAN PASS** — `python -W error verify_hh_eft_cross_section_positivity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HhEftCrossSectionPositivity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Wilson-coefficient EFT points confirming quadratic completion non-negativity and exact SM chi^2 fit minima
- Formalized 20 Init-only Lean 4.36.0 theorems including sigma2c_complete_square, sigma2c_scaled_nonneg, and chi2Bin_shift (ALL_ZERO_BAD)
