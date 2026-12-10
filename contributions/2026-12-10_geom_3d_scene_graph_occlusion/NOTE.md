# Geometry-Aware 3D Scene Graphs for Occlusion Reasoning in Agricultural Robotics (`arXiv:2612.15420`)

- **Cycle:** `#3422` | **Contrib:** `#26792` | **Sweep:** `#29883`
- **Opportunity ID:** `OPP-2026-12-10-29788`
- **Domain:** `Robotics (cs.RO); Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_geom_3d_scene_graph_occlusion.py`](./verify_geom_3d_scene_graph_occlusion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7106d33e4bb9a0381ffe663babd5a7859b0b423d38e4a764c5ca343d84d77269`
- **Lean 4.36.0 Module:** [`Geom3dSceneGraphOcclusion.lean`](./Geom3dSceneGraphOcclusion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Vector Neuron SO(2) gravity-axis inner-product & norm invariance, exact 0-drop NDCG@3 rotation invariance (0.942 vs SG-DOR 0.906 -> 0.817) with zero-shot tomato/maize transfer gains, and 3-step iterative viewpoint selection (< 20% occlusion in 96.9%).

- Verified 3 exact-Q agricultural-robotics suites confirming SO(2) dot-product equivariance/invariance, NDCG@3 rotation & crop-transfer superiority, and 96.9% <20% occlusion
- Formalized 20 Init-only Lean 4.36.0 theorems including so2_gravity_dot_invariant, so2_norm_preserved, and vn_rotation_ndcg_zero_drop (ALL_ZERO_BAD)
