# Sweep #20529 — SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation (`arXiv:2612.11628`, Cycle #2077)

- **Date:** 2026-12-08
- **Paper:** *SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation*, `arXiv:2612.11628` (`3D Spatial Vision-Language-Action Robotics (cs.RO)`)
- **Contribution:** [#18743 — `contributions/2026-12-08_spavla_affine_depth_backprojection/NOTE.md`](../contributions/2026-12-08_spavla_affine_depth_backprojection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20559` | **Verifier SHA-256:** `8a4ed561a9ec19810783ab43cc2dbbc8044f4c145730a2a830269685832242a4`
- **Verification:** **CLEAN PASS** — `python -W error verify_spavla_affine_depth_backprojection.py` -> `CHECKS=6`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpavlaAffineDepthBackprojection.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 6 exact-Q depth scaling pipelines and rational 3-4-5 Pythagorean SO(3) rigid-body back-projection norm invariances
- Formalized 20 Init-only Lean 4.36.0 theorems including rot2_preserves_sq_norm, affineDepth_mono, and rotVecNormSq_unit_345 (ALL_ZERO_BAD)
