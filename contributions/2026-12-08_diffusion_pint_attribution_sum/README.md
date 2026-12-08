# Cycle #2163 — Diffusion PINT Attribution Telescoping & Norm Positivity (`arXiv:2612.11381`)

- **Paper:** Yang Tan, Kushagra Gupta, Jingqi Li, Ufuk Topcu, David Fridovich-Keil, *Tracing Predicted-Noise Changes for Diffusion Data Attribution*, [`arXiv:2612.11381`](https://arxiv.org/abs/2612.11381) (`cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_diffusion_pint_attribution_sum.py`](./verify_diffusion_pint_attribution_sum.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/DiffusionPintAttributionSum.lean`](./lean/DiffusionPintAttributionSum.lean)

## Verified Core Results
1. **Path-Integral Noise Attribution (`eq:pint_k`, `equ:PINT`):** Exact rational verification of checkpoint sum attribution $A_{\text{PINT}}^k = -\sum_{t=1}^{C-1} \eta_t J_{t,k} \nabla_\theta \ell_k(\theta_t, z_i)$ linearity and nonnegativity of expectation $\mathbb{E}_k \|A_{\text{PINT}}^k\|_2^2 \ge 0$.
2. **Trajectory Noise Residual Mean (`eq:lds_traj`):** Exact rational checks on multi-step denoising residual trajectory averages across sampling schedules.
