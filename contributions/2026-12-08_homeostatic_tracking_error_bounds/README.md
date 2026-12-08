# Cycle #2139 — Biophysical Homeostatic Control Tracking & Noise Variance Decomposition (`arXiv:2612.11445`)

- **Paper:** Gašper Tkačik, *Homeostatic control strategies under biophysical constraints*, [`arXiv:2612.11445`](https://arxiv.org/abs/2612.11445) (`physics.bio-ph`, `nlin.AO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_homeostatic_tracking_error_bounds.py`](./verify_homeostatic_tracking_error_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/HomeostaticTrackingErrorBounds.lean`](./lean/HomeostaticTrackingErrorBounds.lean)

## Verified Core Results
1. **Homeostatic Squared Tracking Cost & Shift Collapse (`eq:tracking`):** Exact rational checks on $D = \frac1N \sum (x_i - x_0)^2 = \frac1N \sum x_i^2$ when centered at $x_0 = 0$, plus bias-variance decomposition $\mathbb{E}[(x - x_0)^2] = \operatorname{Var}(x) + (\mathbb{E}[x] - x_0)^2 \ge \operatorname{Var}(x)$.
2. **Observation Noise & Push-Pull Rate Balance (`eq:x`, `eq:observations`):** Exact checks on $\hat{x} - x = \sigma_i \eta_i$ and zero-drift homeostatic balance $-k x + s + u_p - u_d = 0$ cleanly in $\mathbb{Q}$.
