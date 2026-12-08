# Cycle #2049 — Surface-Structured Deformation Graphs & Bhattacharyya Support Bounds (`arXiv:2612.11546`)

- **Paper:** Van Bang Nguyen, Duc Manh Do, Xiem HoangVan, Thanh Nguyen Canh, *Surface-Structured Deformation Graphs for Dynamic 3D Gaussian Splatting in Colonoscopy*, [`arXiv:2612.11546`](https://arxiv.org/abs/2612.11546) (`cs.CV`, `cs.RO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_colonoscopy_deformation_bhattacharyya_overlap.py`](./verify_colonoscopy_deformation_bhattacharyya_overlap.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ColonoscopyDeformationBhattacharyyaOverlap.lean`](./lean/ColonoscopyDeformationBhattacharyyaOverlap.lean)

## Verified Core Results
1. **Bhattacharyya Support Overlap Metric Bounds (`eq:support_overlap`, `eq:pos_comp`):** Exact squared-rational verification that $s_{ij} = \sum_{m \in S_i \cap S_j} \sqrt{p_{im} p_{jm}}$ obeys $s_{ii} = 1$, disjoint support vanishing $s_{ij} = 0$, symmetry $s_{ij} = s_{ji}$, and $0 \le s_{ij}^2 \le \left(\sum_m p_{im}\right)\left(\sum_m p_{jm}\right) = 1$.
2. **Anisotropic Edge Stiffness & Alpha-Composited Depth Bounds (`eq:render`, `eq:pos_comp`):** Exact rational checks on regularized stiffness denominators $h_{ij} = \epsilon_s + (1 - \epsilon_s) s_{ij} \in [\epsilon_s, 1] > 0$, positive anisotropic numerator $\|\Delta_{ij}\|_2^2 + \lambda_n (\Delta_{ij}^\top \nu_i)^2 \ge 0$, and normalized volume-rendered depth bounded in $[\min d_i, \max d_i]$.
