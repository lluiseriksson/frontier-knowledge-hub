# Cycle #2177 — Optimal Pooled Subsampling Horvitz-Thompson Weights (`arXiv:2612.11341`)

- **Paper:** Lin Wang, Nan Miles Xi, *Optimal subsampling beyond first order: pooling with a self-sizing pilot*, [`arXiv:2612.11341`](https://arxiv.org/abs/2612.11341) (`stat.ME`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_self_sizing_pilot_calibration_weights.py`](./verify_self_sizing_pilot_calibration_weights.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SelfSizingPilotCalibrationWeights.lean`](./lean/SelfSizingPilotCalibrationWeights.lean)

## Verified Core Results
1. **Self-Sizing Two-Stage Inclusion Probabilities (`eq:explicit`):** Exact rational checks on $u = \alpha\beta$, $q_i = \beta(\alpha + (1-\alpha)r_i)$, and conditional stage-2 rate $\pi_i = \frac{\beta(1-\alpha)r_i}{1 - u}$ yielding exact pooled conservation $u + (1-u)\pi_i = q_i$.
2. **Design-Unbiased Convex Weighting (`eq:weighted`, `prop:pooling`):** Exact verification that $g_i = \frac{\omega_i}{u}$ and $h_i = \frac{1 - \omega_i}{(1-u)\pi_i}$ satisfy $\mathbb{E}[A_i g_i + (1-A_i)B_i h_i] = 1$ identically across $\omega_i \in [0, 1]$.
