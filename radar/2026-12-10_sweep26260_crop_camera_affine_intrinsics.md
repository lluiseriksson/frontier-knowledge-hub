# Sweep #26260 — A Crop Is a Camera Change: Auditing Preprocessing-Induced Geometry Drift in Feed-Forward 3D Reconstruction (`arXiv:2612.09540`, Cycle #2914)

- **Date:** 2026-12-10
- **Paper:** *A Crop Is a Camera Change: Auditing Preprocessing-Induced Geometry Drift in Feed-Forward 3D Reconstruction*, `arXiv:2612.09540` (`Computer Vision & Multi-View Geometry (cs.CV)`)
- **Contribution:** [#23679 — `contributions/2026-12-10_crop_camera_affine_intrinsics/NOTE.md`](../contributions/2026-12-10_crop_camera_affine_intrinsics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26165` | **Verifier SHA-256:** `c5914b73c34d7254a5aa0abe2e01da75a54394f16732da70f0561a854255efb6`
- **Verification:** **CLEAN PASS** — `python -W error verify_crop_camera_intrinsics.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CropCameraIntrinsics.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 3x3 projective suites covering upper-triangular K' closure, exact affine crop inverse, Pythagorean SO(3) trace bounds, and optimal scale AbsRel=0
- Formalized 20 Init-only Lean 4.36.0 theorems including composed_affine_scale_det, so3_trace_to_cos_bounds, and depth_absrel_exact_scale_zero (ALL_ZERO_BAD)
