# SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation (`arXiv:2612.11628`)

- **Cycle:** `#2077` | **Contrib:** `#18743` | **Sweep:** `#20529`
- **Opportunity ID:** `OPP-2026-12-08-20559`
- **Domain:** `3D Spatial Vision-Language-Action Robotics (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_spavla_affine_depth_backprojection.py`](./verify_spavla_affine_depth_backprojection.py) — `CHECKS=6`, `OVERALL: ALL PASS`, `CERT_SHA256=8a4ed561a9ec19810783ab43cc2dbbc8044f4c145730a2a830269685832242a4`
- **Lean 4.36.0 Module:** [`lean/SpavlaAffineDepthBackprojection.lean`](./lean/SpavlaAffineDepthBackprojection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies monotonic focal-scaled affine depth calibration D_t = a*(f_x/300)*D_raw + b and exact SO(3) rigid back-projection norm conservation.

- Verified 6 exact-Q depth scaling pipelines and rational 3-4-5 Pythagorean SO(3) rigid-body back-projection norm invariances
- Formalized 20 Init-only Lean 4.36.0 theorems including rot2_preserves_sq_norm, affineDepth_mono, and rotVecNormSq_unit_345 (ALL_ZERO_BAD)
