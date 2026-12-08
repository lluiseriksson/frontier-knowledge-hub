# Sweep #20551 — WorldBind: Explicit Correspondence Makes 4D Composition Easy (`arXiv:2612.11686`, Cycle #2099)

- **Date:** 2026-12-08
- **Paper:** *WorldBind: Explicit Correspondence Makes 4D Composition Easy*, `arXiv:2612.11686` (`4D Scene Composition & Rigid Geometry (cs.CV)`)
- **Contribution:** [#18765 — `contributions/2026-12-08_worldbind_rigid_backproj_view_angle/NOTE.md`](../contributions/2026-12-08_worldbind_rigid_backproj_view_angle/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20581` | **Verifier SHA-256:** `cd78e15cc8896b38df10d95f7ce8e6278df589cb0dddd84f68effd3fcfc3330b`
- **Verification:** **CLEAN PASS** — `python -W error verify_worldbind_rigid_backproj_view_angle.py` -> `CHECKS=5`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WorldbindRigidBackprojViewAngle.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 5 exact-Q SO(3) 3D-to-2D-to-3D round-trip reconstructions and normalized multi-condition CFG weight partitions
- Formalized 20 Init-only Lean 4.36.0 theorems including cfgWeightNum_conservation, proj_xy_norm_preserved, and view_cone_bound_nonneg (ALL_ZERO_BAD)
