# Cycle #2169 — FootAnchor 3D Camera-to-World Mesh Rigidity & Scale Anchor (`arXiv:2612.11369`)

- **Paper:** Ti Wang, Xiaohang Yu, Mackenzie Weygandt Mathis, *FootAnchor: Gait-Grounded Metric Scale Refinement for Online 3D Mesh Recovery*, [`arXiv:2612.11369`](https://arxiv.org/abs/2612.11369) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_footanchor_mesh_scale_transform.py`](./verify_footanchor_mesh_scale_transform.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/FootAnchorMeshScaleTransform.lean`](./lean/FootAnchorMeshScaleTransform.lean)

## Verified Core Results
1. **Rigid Camera-to-World Mesh Transformation (`eq:camera_mesh`, `eq:world_mesh`):** Exact rational orthogonal rotation verification $V_w = R_t (\mathrm{SMPL}_k(\theta_t, \beta_t) + T_t) + \hat C_t$ preserving pairwise Euclidean vertex distances $\|V_{w,i} - V_{w,j}\|_2^2 = \|\mathrm{SMPL}_i - \mathrm{SMPL}_j\|_2^2$.
2. **PRIMA Depth Metric Scale Anchoring (`eq:prima_size`):** Exact checks on $r_t \cdot z^{\text{PRIMA}} = z^{\text{DD}}$ depth rescaling consistency across gait cycles.
