# Cycle #2099 — WorldBind 4D Rigid Pinhole Inverse & Visibility Half-Space (`arXiv:2612.11686`)

- **Paper:** Jiahan Zhang, Shaoteng Liu, Tianyu Wang et al., *WorldBind: Explicit Correspondence Makes 4D Composition Easy*, [`arXiv:2612.11686`](https://arxiv.org/abs/2612.11686) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_worldbind_rigid_backproj_view_angle.py`](./verify_worldbind_rigid_backproj_view_angle.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/WorldbindRigidBackprojViewAngle.lean`](./lean/WorldbindRigidBackprojViewAngle.lean)

## Verified Core Results
1. **Rigid Camera-to-World Forward/Inverse Correspondence (`eq:worldbend:projection`, `eq:worldbend:backprojection`):** Exact rational `SO(3)` verification that `p_world = R^T (D K^{-1} u_tilde - t)` exactly inverts `u_tilde = (1/D) K (R p_world + t)` for arbitrary invertible intrinsics `K` and orthogonal `R`.
2. **Visibility Angle Bound & Multi-Control Velocity Weights (`eq:worldbend:view-angle`, `3_method.tex`):** Exact check on squared cosine cone inequality `(n^T d)^2 >= cos^2(theta_max) ||n||^2 ||d||^2` and CFG affine interpolation weights summing identically to `1`.
