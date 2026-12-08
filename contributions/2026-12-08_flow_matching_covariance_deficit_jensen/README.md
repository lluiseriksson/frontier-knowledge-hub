# Cycle #2059 — Flow Matching Conditional-Mean Jensen Concentration & Covariance Deficit (`arXiv:2612.11580`)

- **Paper:** Shigui Li, Jian Xu, Wei Chen, Junmei Yang, Fei Wang, Daiguo Zhou, Delu Zeng, *Inference-Time Self-Aligned Drift for Few-Step Flow Matching*, [`arXiv:2612.11580`](https://arxiv.org/abs/2612.11580) (`cs.LG`, `cs.CV`, `stat.ML`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_flow_matching_covariance_deficit_jensen.py`](./verify_flow_matching_covariance_deficit_jensen.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/FlowMatchingCovarianceDeficitJensen.lean`](./lean/FlowMatchingCovarianceDeficitJensen.lean)

## Verified Core Results
1. **Conditional-Mean Concentration & Exact Variance Deficit (`prop:covariance_deficit`):** Exact finite-state conditional expectation verification that $y = \mathbb{E}[X_{t+h} \mid X_t]$ preserves first moments $\mathbb{E}[y] = \mathbb{E}[X_{t+h}]$ while suffering exact second-moment shrinkage $\mathbb{E}[\|X_{t+h}\|_2^2] - \mathbb{E}[\|y\|_2^2] = \mathbb{E}[\operatorname{Tr}(\operatorname{Cov}(X_{t+h} \mid X_t))] \ge 0$ for every convex quadratic energy.
2. **Probability-Flow Drift & Rectified-Flow Velocity (`eq:score_flow_relation`, `eq:population_path`):** Exact rational checks on $v(x, t) = b(x, t) - \frac{g(t)^2}{2} s(x, t)$ and optimal transport path $x_t = (1-t)\epsilon + t x_{\mathrm{data}}$ velocity $u = x_{\mathrm{data}} - \epsilon$.
