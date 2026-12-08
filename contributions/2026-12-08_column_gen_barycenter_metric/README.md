# Cycle #2194 — Column-Generation Barycenter Feature Metric (`arXiv:2612.11297`)

- **Paper:** Sabrina Akniou, Zsuzsanna Roka, Nicolas Jozefowiez, Pierre Laroche, Anass Nagih, *A supervised learning filter for column selection in column generation-and-enumeration algorithm*, [`arXiv:2612.11297`](https://arxiv.org/abs/2612.11297) (`cs.LG`, `math.OC`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_column_gen_barycenter_metric.py`](./verify_column_gen_barycenter_metric.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ColumnGenBarycenterMetric.lean`](./lean/ColumnGenBarycenterMetric.lean)

## Verified Core Results
1. **LP & IP Barycenter Feature Distances (`eq:feature-barycenter-relax`, `eq:feature-barycenter-entire`):** Exact rational checks on weighted center-of-mass coordinates $(u_{\mathrm{bar}}, v_{\mathrm{bar}}) = \frac{\sum w_i (u_i, v_i)}{\sum w_i}$ confirming minimum total inertia $\sum w_i \|x_i - x_{\mathrm{bar}}\|_2^2 \le \sum w_i \|x_i - x_r\|_2^2$ (parallel-axis theorem) and shift invariance.
2. **2D Col-Filter Feature Norm Positivity:** Exact checks on $(u_{\mathrm{bar}} - u_r)^2 + (v_{\mathrm{bar}} - v_r)^2 \ge 0$ and coordinate symmetry.
