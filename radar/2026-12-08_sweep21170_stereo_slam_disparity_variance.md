# Sweep #21170 — TSDF Surface Verification in Stereo SLAM (`arXiv:2612.11133`, Cycle #2273)

- **Date:** 2026-12-08
- **Paper:** *TSDF Surface Verification in Stereo SLAM*, `arXiv:2612.11133` (`Stereo SLAM & TSDF Surface Uncertainty (cs.CV)`)
- **Contribution:** [#19209 — `contributions/2026-12-08_stereo_slam_disparity_variance/NOTE.md`](../contributions/2026-12-08_stereo_slam_disparity_variance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21200` | **Verifier SHA-256:** `c2006b6a0c58bc5d98fda8e68cbc9884ee0c72648c9f97bd4da5e80d6fe2cc5b`
- **Verification:** **CLEAN PASS** — `python -W error verify_stereo_slam_disparity_variance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StereoSlamDisparityVariance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q rectified stereo SLAM frames confirming depth recovery invariance under x and cx plus variance floor
- Formalized 20 Init-only Lean 4.36.0 theorems including disparity_num_eq, disparity_invar_cx, and tsdfVar_ge_floor (ALL_ZERO_BAD)
