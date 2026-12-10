# Sweep #28919 — Magnon lifetime contrast and the reversal of thermal electric polarization in a model of MnPS_3 (`arXiv:2612.08315`, Cycle #3348)

- **Date:** 2026-12-10
- **Paper:** *Magnon lifetime contrast and the reversal of thermal electric polarization in a model of MnPS_3*, `arXiv:2612.08315` (`Materials Science (cond-mat.mtrl-sci)`)
- **Contribution:** [#25933 — `contributions/2026-12-10_mn_ps3_magnon_contrast_polarization/NOTE.md`](../contributions/2026-12-10_mn_ps3_magnon_contrast_polarization/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28824` | **Verifier SHA-256:** `866523acc6009f45dcfd4ba280d4299b30c7490055e6c4bc3f5d1243158316a9`
- **Verification:** **CLEAN PASS** — `python -W error verify_mn_ps3_magnon_contrast_polarization.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MnPs3MagnonContrastPolarization.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q condensed-matter suites confirming exact sign reversal at contrast R=5/2, odd anisotropy extraction 3/4, and honeycomb vector closure
- Formalized 20 Init-only Lean 4.36.0 theorems including reversal_threshold_sign, odd_even_part_recover, and sublattice_anisotropy_diff (ALL_ZERO_BAD)
