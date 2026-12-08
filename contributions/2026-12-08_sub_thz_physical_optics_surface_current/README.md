# Cycle #2189 — Sub-THz Physical Optics Surface Current & Tangent Orthogonality (`arXiv:2612.11399`)

- **Paper:** Junjie Wu, Md Hasibul Islam, Hichem Guerboukha, Shuai Nie, *Countering Scattering Using Near-Field Structured Beams at Sub-Terahertz Frequencies*, [`arXiv:2612.11399`](https://arxiv.org/abs/2612.11399) (`eess.SP`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_sub_thz_physical_optics_surface_current.py`](./verify_sub_thz_physical_optics_surface_current.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SubThzPhysicalOpticsSurfaceCurrent.lean`](./lean/SubThzPhysicalOpticsSurfaceCurrent.lean)

## Verified Core Results
1. **Physical-Optics Surface Current Orthogonality (`eq:H_and_J`):** Exact 3D rational cross-product verification of $\mathbf{J}_s = 2 \hat{\mathbf{n}} \times \mathbf{H}_i$ confirming strict tangential confinement $\hat{\mathbf{n}} \cdot \mathbf{J}_s = 0$ and magnetic orthogonality $\mathbf{H}_i \cdot \mathbf{J}_s = 0$.
2. **Rough Profile Surface Normal (`eq:local_unit_normal`):** Exact checks on tangent-normal pairing $(-h'(x), 1) \cdot (1, h'(x)) = 0$ and squared length $1 + h'(x)^2 \ge 1$.
