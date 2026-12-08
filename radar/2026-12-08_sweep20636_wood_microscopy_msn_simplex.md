# Sweep #20636 — Pretrained Vision Transformers for Wood Microscopy via Masked Siamese Networks (`arXiv:2612.11327`, Cycle #2184)

- **Date:** 2026-12-08
- **Paper:** *Pretrained Vision Transformers for Wood Microscopy via Masked Siamese Networks*, `arXiv:2612.11327` (`Masked Siamese ViTs & Balanced Species Classification (cs.LG, cs.CV)`)
- **Contribution:** [#18850 — `contributions/2026-12-08_wood_microscopy_msn_simplex/NOTE.md`](../contributions/2026-12-08_wood_microscopy_msn_simplex/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20666` | **Verifier SHA-256:** `abc3c9e3532d0f7dc12b82ad093a572d0040eb59475b4ee5a32952f1e34e431d`
- **Verification:** **CLEAN PASS** — `python -W error verify_wood_microscopy_msn_simplex.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WoodMicroscopyMsnSimplex.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multi-view probability poolings on the K-simplex and species-balanced recall metrics
- Formalized 20 Init-only Lean 4.36.0 theorems including pool2_uniform, speciesErr_nonneg, and msnQuadReg_shift (ALL_ZERO_BAD)
