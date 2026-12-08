# Cycle #2152 — ExoMend Plug-in Residual Gradient & Mask Weights (`arXiv:2612.11406`)

- **Paper:** Shusen Ma, Wanying Li, Yangchun Xie, Xudong Zuo, Yun-Bo Zhao, *ExoMend: Plug-in Residual Correction for Irregular Time Series Forecasting with Exogenous Variables*, [`arXiv:2612.11406`](https://arxiv.org/abs/2612.11406) (`cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_exomend_plugin_residual_drift.py`](./verify_exomend_plugin_residual_drift.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ExomendPluginResidualDrift.lean`](./lean/ExomendPluginResidualDrift.lean)

## Verified Core Results
1. **Additive Plug-in Decomposition (`eq:exo-prediction`):** Exact checks on $\widehat{y}(q) = f(q) + c(q) + u(q)$ separation between base predictor $f$, contextual corrector $c$, and exogenous update $u$.
2. **Exponentially Tilted Group Gradient & Window Masses (`eq:influence`, `m_j^-`, `m_j^+`):** Exact rational checks on $\frac{\partial \mathcal{L}_c}{\partial R_g} = \frac{p_g}{2} + \frac{\bar B}{2 D_g} \pi_g$ sum normalization $\sum_g p_g = \sum_g \pi_g = 1$ and left/right window mass positivity.
