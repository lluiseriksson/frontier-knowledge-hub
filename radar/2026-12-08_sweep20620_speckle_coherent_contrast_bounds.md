# Sweep #20620 — Overcoming Coherent Rayleigh Speckle Limitations for Resolution Beyond the Sparrow Criterion (`arXiv:2612.11380`, Cycle #2168)

- **Date:** 2026-12-08
- **Paper:** *Overcoming Coherent Rayleigh Speckle Limitations for Resolution Beyond the Sparrow Criterion*, `arXiv:2612.11380` (`Rayleigh Speckle Suppression & Diffraction Imaging (physics.optics)`)
- **Contribution:** [#18834 — `contributions/2026-12-08_speckle_coherent_contrast_bounds/NOTE.md`](../contributions/2026-12-08_speckle_coherent_contrast_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20650` | **Verifier SHA-256:** `5c15d66e6f3c226ea3ca691aca30bbbca64cf930fcf2ac857a75346bd8d36743`
- **Verification:** **CLEAN PASS** — `python -W error verify_speckle_coherent_contrast_bounds.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpeckleCoherentContrastBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q two-source amplitude transport regimes bounded cleanly by twice the incoherent sum
- Formalized 20 Init-only Lean 4.36.0 theorems including jCoh2_decomp, jCoh2_le_twice_incoh, and jCoh2_constructive (ALL_ZERO_BAD)
