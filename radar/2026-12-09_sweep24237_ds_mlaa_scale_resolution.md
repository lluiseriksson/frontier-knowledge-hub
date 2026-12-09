# Sweep #24237 — DS-MLAA: Resolving Crosstalk and Scale Ambiguity in Joint Activity-Attenuation PET Reconstruction (`arXiv:2612.10156`, Cycle #2671)

- **Date:** 2026-12-09
- **Paper:** *DS-MLAA: Resolving Crosstalk and Scale Ambiguity in Joint Activity-Attenuation PET Reconstruction*, `arXiv:2612.10156` (`Medical Physics, PET Joint Activity-Attenuation Reconstruction (physics.med-ph)`)
- **Contribution:** [#21906 — `contributions/2026-12-09_ds_mlaa_scale_resolution/NOTE.md`](../contributions/2026-12-09_ds_mlaa_scale_resolution/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24142` | **Verifier SHA-256:** `30e7dd82c8f46b5c02b139cea112cb5c0eafafabd4228f7d0fe41e48a5c06b3f`
- **Verification:** **CLEAN PASS** — `python -W error verify_ds_mlaa_scale_resolution.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DsMlaaScaleResolution.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q coupled prompt + dual-scatter ray reconstructions at kappa = 7/5, 6/5, 3/2 with zero forward residuals
- Formalized 20 Init-only Lean 4.36.0 theorems including scale_ambiguity_when_unit_kappa, ds_shift_breaks_scale_ambiguity, and scale_multiplier_uniqueness (ALL_ZERO_BAD)
