# Aion: Unified 4D Reconstruction, Tracking, and Forecasting in Continuous Time (`arXiv:2612.15409`)

- **Cycle:** `#3431` | **Contrib:** `#26801` | **Sweep:** `#29892`
- **Opportunity ID:** `OPP-2026-12-11-29797`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_aion_4d_continuous_reconstruction.py`](./verify_aion_4d_continuous_reconstruction.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0d91f11fbc180f4d5cbf889b1490104907f7fe6588810fcac28a0708c7c1a594`
- **Lean 4.36.0 Module:** [`Aion4dContinuousReconstruction.lean`](./Aion4dContinuousReconstruction.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies zero-degree scale-invariant relative pose normalization & composite objective L = L_query + L_cam + lam*L_metric (eq:training_objective), exact least-squares metric LiDAR scale alignment a* = 45/28 with zero normal-equation residual, and ~30% 3D forecasting reduction.

- Verified 3 exact-Q 4D-reconstruction suites confirming homogeneous pose normalization, least-squares normal-equation optimality, and continuous-time spline bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including least_squares_scale_optimality, interp_trajectory_bounded, and scale_invariant_ratio_cancels (ALL_ZERO_BAD)
