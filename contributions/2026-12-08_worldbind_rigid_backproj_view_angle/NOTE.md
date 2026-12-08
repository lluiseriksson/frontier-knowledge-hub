# WorldBind: Explicit Correspondence Makes 4D Composition Easy (`arXiv:2612.11686`)

- **Cycle:** `#2099` | **Contrib:** `#18765` | **Sweep:** `#20551`
- **Opportunity ID:** `OPP-2026-12-08-20581`
- **Domain:** `4D Scene Composition & Rigid Geometry (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_worldbind_rigid_backproj_view_angle.py`](./verify_worldbind_rigid_backproj_view_angle.py) — `CHECKS=5`, `OVERALL: ALL PASS`, `CERT_SHA256=cd78e15cc8896b38df10d95f7ce8e6278df589cb0dddd84f68effd3fcfc3330b`
- **Lean 4.36.0 Module:** [`lean/WorldbindRigidBackprojViewAngle.lean`](./lean/WorldbindRigidBackprojViewAngle.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact SO(3) rigid pinhole forward/inverse correspondence p = R^T(D K^{-1} u - t) and affine CFG multi-branch weight conservation.

- Verified 5 exact-Q SO(3) 3D-to-2D-to-3D round-trip reconstructions and normalized multi-condition CFG weight partitions
- Formalized 20 Init-only Lean 4.36.0 theorems including cfgWeightNum_conservation, proj_xy_norm_preserved, and view_cone_bound_nonneg (ALL_ZERO_BAD)
