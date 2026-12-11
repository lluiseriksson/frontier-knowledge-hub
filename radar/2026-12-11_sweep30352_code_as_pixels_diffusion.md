# Sweep #30352 — Code as Pixels: Language Model Programs for Better Image Diffusion (`arXiv:2612.17346`, Cycle #3446)

- **Date:** 2026-12-11
- **Paper:** *Code as Pixels: Language Model Programs for Better Image Diffusion*, `arXiv:2612.17346` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#27201 — `contributions/2026-12-11_code_as_pixels_diffusion/NOTE.md`](../contributions/2026-12-11_code_as_pixels_diffusion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30257` | **Verifier SHA-256:** `b704cd34d7ffaae73fcdade32181a4bcacc946d4ea3b4d3ae789be1a24099cad`
- **Verification:** **CLEAN PASS** — `python -W error verify_code_as_pixels_diffusion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CodeAsPixelsDiffusion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q flow/diffusion-program suites confirming preview-difference velocity recovery, convex state reconstruction, and unified guidance equivalence
- Formalized 20 Init-only Lean 4.36.0 theorems including preview_diff_recovers_velocity, preview_convex_reconstructs_xk, and unified_velocity_equivalence (ALL_ZERO_BAD)
