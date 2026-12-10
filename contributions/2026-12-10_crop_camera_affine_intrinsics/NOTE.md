# A Crop Is a Camera Change: Auditing Preprocessing-Induced Geometry Drift in Feed-Forward 3D Reconstruction (`arXiv:2612.09540`)

- **Cycle:** `#2914` | **Contrib:** `#23679` | **Sweep:** `#26260`
- **Opportunity ID:** `OPP-2026-12-10-26165`
- **Domain:** `Computer Vision & Multi-View Geometry (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_crop_camera_intrinsics.py`](./verify_crop_camera_intrinsics.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c5914b73c34d7254a5aa0abe2e01da75a54394f16732da70f0561a854255efb6`
- **Lean 4.36.0 Module:** [`CropCameraIntrinsics.lean`](./CropCameraIntrinsics.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies projective crop-resize affine intrinsics update K' = A K eq:camera-update, affine group composition C = B A eq:composed-affine, exact SO(3) trace cosine bounds eq:rotation-error, and scale-invariant depth error cancellation.

- Verified 3 exact-Q 3x3 projective suites covering upper-triangular K' closure, exact affine crop inverse, Pythagorean SO(3) trace bounds, and optimal scale AbsRel=0
- Formalized 20 Init-only Lean 4.36.0 theorems including composed_affine_scale_det, so3_trace_to_cos_bounds, and depth_absrel_exact_scale_zero (ALL_ZERO_BAD)
