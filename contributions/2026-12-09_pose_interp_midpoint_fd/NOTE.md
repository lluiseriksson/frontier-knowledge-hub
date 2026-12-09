# PIS: Pose-Interpolation Smoothness for Skinning Weight Refinement (`arXiv:2612.10443`)

- **Cycle:** `#2572` | **Contrib:** `#21462` | **Sweep:** `#23693`
- **Opportunity ID:** `OPP-2026-12-09-23598`
- **Domain:** `Computer Graphics, Skinning Weight Refinement & Midpoint Smoothness (cs.GR, cs.CV)`
- **Python Verifier (`-W error`):** [`verify_pose_interp_midpoint_fd.py`](./verify_pose_interp_midpoint_fd.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=52f93ed29f02ffd977eb5af71971dc0ecd67c5d8729bb5a1eabbb7004ee36940`
- **Lean 4.36.0 Module:** [`lean/PoseInterpMidpointFd.lean`](./lean/PoseInterpMidpointFd.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact second-order midpoint finite-difference identity f((x1+x2)/2) - (f(x1)+f(x2))/2 = -(1/8)f''*(x2-x1)^2 on cubics and affine vanishing.

- Verified 3 exact-Q midpoint finite-difference curvature identities on cubics, affine vanishing, and LBS simplex bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including midpoint_quadratic_residual, midpoint_affine_zero, and pis_residual_sq_nonneg (ALL_ZERO_BAD)
