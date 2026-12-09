# Sweep #23693 — PIS: Pose-Interpolation Smoothness for Skinning Weight Refinement (`arXiv:2612.10443`, Cycle #2572)

- **Date:** 2026-12-09
- **Paper:** *PIS: Pose-Interpolation Smoothness for Skinning Weight Refinement*, `arXiv:2612.10443` (`Computer Graphics, Skinning Weight Refinement & Midpoint Smoothness (cs.GR, cs.CV)`)
- **Contribution:** [#21462 — `contributions/2026-12-09_pose_interp_midpoint_fd/NOTE.md`](../contributions/2026-12-09_pose_interp_midpoint_fd/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23598` | **Verifier SHA-256:** `52f93ed29f02ffd977eb5af71971dc0ecd67c5d8729bb5a1eabbb7004ee36940`
- **Verification:** **CLEAN PASS** — `python -W error verify_pose_interp_midpoint_fd.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PoseInterpMidpointFd.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q midpoint finite-difference curvature identities on cubics, affine vanishing, and LBS simplex bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including midpoint_quadratic_residual, midpoint_affine_zero, and pis_residual_sq_nonneg (ALL_ZERO_BAD)
