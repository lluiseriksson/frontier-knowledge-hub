# TSDF Surface Verification in Stereo SLAM (`arXiv:2612.11133`)

- **Cycle:** `#2273` | **Contrib:** `#19209` | **Sweep:** `#21170`
- **Opportunity ID:** `OPP-2026-12-08-21200`
- **Domain:** `Stereo SLAM & TSDF Surface Uncertainty (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_stereo_slam_disparity_variance.py`](./verify_stereo_slam_disparity_variance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c2006b6a0c58bc5d98fda8e68cbc9884ee0c72648c9f97bd4da5e80d6fe2cc5b`
- **Lean 4.36.0 Module:** [`lean/StereoSlamDisparityVariance.lean`](./lean/StereoSlamDisparityVariance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rectified stereo projection disparity u_L - u_R = f*B/z principal-point cancellation and TSDF measurement variance floor.

- Verified 3 exact-Q rectified stereo SLAM frames confirming depth recovery invariance under x and cx plus variance floor
- Formalized 20 Init-only Lean 4.36.0 theorems including disparity_num_eq, disparity_invar_cx, and tsdfVar_ge_floor (ALL_ZERO_BAD)
