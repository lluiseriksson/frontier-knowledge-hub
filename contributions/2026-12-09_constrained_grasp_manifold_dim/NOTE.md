# Nonlinear contact force regulation in coupled Euler--Lagrange systems: Application to robotic grasping (`arXiv:2612.10730`)

- **Cycle:** `#2454` | **Contrib:** `#20580` | **Sweep:** `#22686`
- **Opportunity ID:** `OPP-2026-12-09-22276`
- **Domain:** `Coupled Euler-Lagrange Grasping Manifolds & Virtual Work (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_constrained_grasp_manifold_dim.py`](./verify_constrained_grasp_manifold_dim.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9247da669a9f6cb6e8cad257b3f75ecd6369cacc6f05689a3888090ec19e00b7`
- **Lean 4.36.0 Module:** [`lean/ConstrainedGraspManifoldDim.lean`](./lean/ConstrainedGraspManifoldDim.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies constrained configuration manifold dimension dim(M) = n_phi + n_psi + n_z - n_c, virtual work annihilation on tangent space, and kinetic PSD.

- Verified 3 exact-Q manifold dimension accounting, tangent virtual-work annihilation, and diagonal kinetic energy PSD checks
- Formalized 20 Init-only Lean 4.36.0 theorems including manifold_dim_split_q, virt_work_tangent_zero, and kin_quad_scale_vel (ALL_ZERO_BAD)
