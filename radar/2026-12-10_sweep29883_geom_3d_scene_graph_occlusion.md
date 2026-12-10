# Sweep #29883 — Geometry-Aware 3D Scene Graphs for Occlusion Reasoning in Agricultural Robotics (`arXiv:2612.15420`, Cycle #3422)

- **Date:** 2026-12-10
- **Paper:** *Geometry-Aware 3D Scene Graphs for Occlusion Reasoning in Agricultural Robotics*, `arXiv:2612.15420` (`Robotics (cs.RO); Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#26792 — `contributions/2026-12-10_geom_3d_scene_graph_occlusion/NOTE.md`](../contributions/2026-12-10_geom_3d_scene_graph_occlusion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29788` | **Verifier SHA-256:** `7106d33e4bb9a0381ffe663babd5a7859b0b423d38e4a764c5ca343d84d77269`
- **Verification:** **CLEAN PASS** — `python -W error verify_geom_3d_scene_graph_occlusion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Geom3dSceneGraphOcclusion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q agricultural-robotics suites confirming SO(2) dot-product equivariance/invariance, NDCG@3 rotation & crop-transfer superiority, and 96.9% <20% occlusion
- Formalized 20 Init-only Lean 4.36.0 theorems including so2_gravity_dot_invariant, so2_norm_preserved, and vn_rotation_ndcg_zero_drop (ALL_ZERO_BAD)
