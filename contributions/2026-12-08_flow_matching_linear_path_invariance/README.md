# Cycle #2133 — ACUC-FM Linear Flow Interpolation & Velocity Error Conservation (`arXiv:2612.11458`)

- **Paper:** Yanping Wu, Edmond S. L. Ho, Dezong Zhao, David Flynn, Chongfeng Wei, *ACUC-FM: Anchored Contextual Utility-Calibrated Flow Matching for Multi-Agent Interactive Trajectory Prediction*, [`arXiv:2612.11458`](https://arxiv.org/abs/2612.11458) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_flow_matching_linear_path_invariance.py`](./verify_flow_matching_linear_path_invariance.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/FlowMatchingLinearPathInvariance.lean`](./lean/FlowMatchingLinearPathInvariance.lean)

## Verified Core Results
1. **Conditional Flow Linear Interpolation (`eq:prelim_path`):** Exact rational checks on $\boldsymbol{z}_\tau = (1 - \tau)\boldsymbol{\epsilon} + \tau \boldsymbol{y}$ confirming endpoints $\boldsymbol{z}_0 = \boldsymbol{\epsilon}, \boldsymbol{z}_1 = \boldsymbol{y}$, convex interval containment $\min(\epsilon, y) \le z_\tau \le \max(\epsilon, y)$, and exact difference proportionality $z_{\tau_2} - z_{\tau_1} = (\tau_2 - \tau_1)(y - \epsilon)$.
2. **Zero-Residual CFM Objective Identity (`main.tex`):** Exact check that when $\boldsymbol{v}_\theta(\boldsymbol{z}_\tau) = \boldsymbol{y} - \boldsymbol{\epsilon}$, per-sample $\mathcal{L}_{\mathrm{CFM}}$ vanishes identically while remaining $\ge 0$ everywhere.
