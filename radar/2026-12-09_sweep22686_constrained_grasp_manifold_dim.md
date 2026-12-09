# Sweep #22686 — Nonlinear contact force regulation in coupled Euler--Lagrange systems: Application to robotic grasping (`arXiv:2612.10730`, Cycle #2454)

- **Date:** 2026-12-09
- **Paper:** *Nonlinear contact force regulation in coupled Euler--Lagrange systems: Application to robotic grasping*, `arXiv:2612.10730` (`Coupled Euler-Lagrange Grasping Manifolds & Virtual Work (eess.SY)`)
- **Contribution:** [#20580 — `contributions/2026-12-09_constrained_grasp_manifold_dim/NOTE.md`](../contributions/2026-12-09_constrained_grasp_manifold_dim/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22276` | **Verifier SHA-256:** `9247da669a9f6cb6e8cad257b3f75ecd6369cacc6f05689a3888090ec19e00b7`
- **Verification:** **CLEAN PASS** — `python -W error verify_constrained_grasp_manifold_dim.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ConstrainedGraspManifoldDim.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q manifold dimension accounting, tangent virtual-work annihilation, and diagonal kinetic energy PSD checks
- Formalized 20 Init-only Lean 4.36.0 theorems including manifold_dim_split_q, virt_work_tangent_zero, and kin_quad_scale_vel (ALL_ZERO_BAD)
