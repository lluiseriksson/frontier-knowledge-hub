# Cycle #2122 — Spatial Latent World-Model Ray Termination & Metric Margins (`arXiv:2612.11483`)

- **Paper:** Maciej Lewandowski, Michael Pearce, Tsun-Yi Yang, Thomas J. Cashman, *Placing the Bottleneck: Spatial Latent Scene Representations for World Models*, [`arXiv:2612.11483`](https://arxiv.org/abs/2612.11483) (`cs.CV`, `cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_spatial_latent_ray_termination_gap.py`](./verify_spatial_latent_ray_termination_gap.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SpatialLatentRayTerminationGap.lean`](./lean/SpatialLatentRayTerminationGap.lean)

## Verified Core Results
1. **Clamped Closest-Point Ray Parameter (`neurips_2026.tex`):** Exact rational checks on $\tau_{u,k}^\star = \max(0, -(y^\top v) / \max(\|v\|_2^2, \varepsilon)) \ge 0$ proving orthogonality $(y + \tau^\star v)^\top v = 0$ whenever $y^\top v \le 0$ and $\|v\|_2^2 \ge \varepsilon$.
2. **Relative Metric Distance Gaps (`eq:relative_metric`):** Exact verification that $(\delta^W_{k,i})^2 = d_{i,k}^2 - \min_{i'} d_{i',k}^2 \ge 0$, vanishing identically at the nearest ellipsoid!
