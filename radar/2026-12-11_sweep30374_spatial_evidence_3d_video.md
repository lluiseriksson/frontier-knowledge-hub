# Sweep #30374 — Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding (`arXiv:2612.17323`, Cycle #3468)

- **Date:** 2026-12-11
- **Paper:** *Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding*, `arXiv:2612.17323` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#27223 — `contributions/2026-12-11_spatial_evidence_3d_video/NOTE.md`](../contributions/2026-12-11_spatial_evidence_3d_video/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30279` | **Verifier SHA-256:** `6fd66b75eb53eb5456cb39e10e1a143b98f2cb58657407d4b33c5415c741bc91`
- **Verification:** **CLEAN PASS** — `python -W error verify_spatial_evidence_3d_video.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpatialEvidence3dVideo.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 3D-grounding suites confirming 8-corner centroid & antipodal midpoints, rational SO(3) corner norm invariance, and Stage-1 reprojection loss
- Formalized 20 Init-only Lean 4.36.0 theorems including box_centroid_sum_eight, rigid_rotation_so2_norm_preserved, and cross_view_translation_compose (ALL_ZERO_BAD)
