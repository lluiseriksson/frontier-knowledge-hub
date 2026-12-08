# Cycle #2157 — Dual-Distance Temporal Phase & Trend Metric (`arXiv:2612.11400`)

- **Paper:** Rencai Xu, Changqing Lu, Pei Nie, *Dual-distance optimization for geographically and temporally neural network weighted regression in surface-ocean pCO2 prediction*, [`arXiv:2612.11400`](https://arxiv.org/abs/2612.11400) (`cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_dual_distance_phase_trend.py`](./verify_dual_distance_phase_trend.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/DualDistancePhaseTrend.lean`](./lean/DualDistancePhaseTrend.lean)

## Verified Core Results
1. **Normalized Temporal Trend Metric (`eq:trend-distance`):** Exact checks on $d_{ij}^{\text{trend}} = |t_i - t_j| / T_{\text{span}}$ reflexivity, symmetry, unit normalization $[0, 1]$, and exact triangle inequality.
2. **Unit-Circle Phase Distance (`eq:phase-embedding`, `eq:phase-distance`):** Exact rational checks on Pythagorean phase points $(\cos \theta, \sin \theta)$ satisfying $\frac{1}{2}\|\psi_i - \psi_j\|_2 \in [0, 1]$.
