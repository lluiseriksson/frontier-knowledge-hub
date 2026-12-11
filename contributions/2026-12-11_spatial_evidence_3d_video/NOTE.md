# Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding (`arXiv:2612.17323`)

- **Cycle:** `#3468` | **Contrib:** `#27223` | **Sweep:** `#30374`
- **Opportunity ID:** `OPP-2026-12-11-30279`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_spatial_evidence_3d_video.py`](./verify_spatial_evidence_3d_video.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6fd66b75eb53eb5456cb39e10e1a143b98f2cb58657407d4b33c5415c741bc91`
- **Lean 4.36.0 Module:** [`SpatialEvidence3dVideo.lean`](./SpatialEvidence3dVideo.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies oriented 3D bounding-box 8-corner centroid recovery & antipodal midpoint cancellation (eq:box_corners), exact rational SE(3) rotation orthogonality R_t^T R_t = I & diagonal norm preservation (eq:cross_view_corners), and Stage-1 objective L_CE + lam L_reproj with +13.1 ReVSI gain.

- Verified 3 exact-Q 3D-grounding suites confirming 8-corner centroid & antipodal midpoints, rational SO(3) corner norm invariance, and Stage-1 reprojection loss
- Formalized 20 Init-only Lean 4.36.0 theorems including box_centroid_sum_eight, rigid_rotation_so2_norm_preserved, and cross_view_translation_compose (ALL_ZERO_BAD)
