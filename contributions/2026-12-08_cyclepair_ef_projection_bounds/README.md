# Cycle #2119 — CyclePair-EF Cardiac Cycle Prototype Projection & Ordering (`arXiv:2612.11489`)

- **Paper:** Yinhao Wu, Chu Chen, Sheng Zhou, Haiqing Li, Jian Xu, Hehuan Ma, Junzhou Huang, *CyclePair-EF: Cardiac Cycle-Aware Prototype Reasoning over Ventricular Volume Changes for Left Ventricular Ejection Fraction Estimation*, [`arXiv:2612.11489`](https://arxiv.org/abs/2612.11489) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_cyclepair_ef_projection_bounds.py`](./verify_cyclepair_ef_projection_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/CyclePairEfProjectionBounds.lean`](./lean/CyclePairEfProjectionBounds.lean)

## Verified Core Results
1. **Prototype Axis Scalar Projection (`main.tex`):** Exact rational checks on $\alpha_{mk} = \frac{(z_m - p_k^L)^\top a_k}{\|a_k\|_2^2}$ where $a_k = p_k^R - p_k^L$, proving endpoint exactness $\alpha(p_k^L) = 0$, $\alpha(p_k^R) = 1$, and midpoint linearity $\alpha(\frac{1}{2}(p_k^L + p_k^R)) = \frac{1}{2}$.
2. **Cardiac Phase Ordering & Periodic Score (`eq:dual_signal`, `main.tex`):** Exact check on strict systolic radius/phase ordering $r^L < r^R$, $|v^L - v^R| \le \delta_v$, and dual periodic score midpoint averaging $s^{\mathrm{per}} = \frac12 (z^I + z^\Delta)$.
