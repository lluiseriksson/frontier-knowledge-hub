# Sweep #22655 — Two-Dimensional Spectroscopy of Bound States in and out of the Continuum (`arXiv:2612.10788`, Cycle #2423)

- **Date:** 2026-12-09
- **Paper:** *Two-Dimensional Spectroscopy of Bound States in and out of the Continuum*, `arXiv:2612.10788` (`Bound-State-in-Continuum Waveguide Dimer Arrays (physics.optics, quant-ph)`)
- **Contribution:** [#20549 — `contributions/2026-12-09_bic_waveguide_dimer_hopping/NOTE.md`](../contributions/2026-12-09_bic_waveguide_dimer_hopping/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22245` | **Verifier SHA-256:** `d03227314a6ea1f4cb731c2381419382d32cebd035c03d15c839f1e664953ca4`
- **Verification:** **CLEAN PASS** — `python -W error verify_bic_waveguide_dimer_hopping.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BicWaveguideDimerHopping.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q alternating SSH dimer hopping ratio, non-Hermitian loss decay negativity, and mode coupling checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dimerMargin_one, dimer_ratio_cross_mono, and lossDecay_neg (ALL_ZERO_BAD)
