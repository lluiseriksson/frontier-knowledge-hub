# Cycle #2039 — PointSplatV2 4D Gaussian Linear Trajectory & Opacity Envelope (`arXiv:2612.11717`)

- **Paper:** Yujie Guo, Lingteng Qiu, Yihui Yang, Yudong Jin, Rui Peng, Zilong Dong, Xiaowei Zhou, *PointSplatV2: Query-Based Feed-Forward 4D Gaussian Reconstruction*, [`arXiv:2612.11717`](https://arxiv.org/abs/2612.11717) (`cs.CV`, `cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_point_splatv2_4d_gaussian_motion.py`](./verify_point_splatv2_4d_gaussian_motion.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/PointSplatV2FourDGaussianMotion.lean`](./lean/PointSplatV2FourDGaussianMotion.lean)

## Verified Core Results
1. **Linear 4D Gaussian Motion Trajectory (`3_method.tex`):** Exact rational checks on $\mu_x(t) = \mu_x + \mathbf{v}\cdot(t - \mu_t)$, verifying exact anchor agreement $\mu_x(\mu_t) = \mu_x$, constant velocity ratio $\frac{\mu_x(t_2) - \mu_x(t_1)}{t_2 - t_1} = \mathbf{v}$, and symmetric midpoint cancellation $\frac{\mu_x(\mu_t + \delta) + \mu_x(\mu_t - \delta)}{2} = \mu_x$.
2. **Temporal Opacity Decay Envelope & GLU Fusion Positivity:** Exact rational verification of Pad\'/tangent upper envelope $\exp(-u) \le (1 + u)^{-1} \le 1$ ($u = \frac{(t - \mu_t)^2}{2\sigma_t^2} \ge 0$) yielding $0 < \alpha(t) \le \alpha$, plus feature concatenation dimension conservation.
