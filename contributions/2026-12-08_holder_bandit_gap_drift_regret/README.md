# Cycle #2118 — Adaptive Continuum-Armed Bandit Suboptimality Gap & Drift (`arXiv:2612.11488`)

- **Paper:** Faiz Akhtar, Monosij Roy, Sujit Gujar, *Adaptive Continuum-Armed Bandits under Hölder Gap Drift*, [`arXiv:2612.11488`](https://arxiv.org/abs/2612.11488) (`cs.LG`, `cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_holder_bandit_gap_drift_regret.py`](./verify_holder_bandit_gap_drift_regret.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/HolderBanditGapDriftRegret.lean`](./lean/HolderBanditGapDriftRegret.lean)

## Verified Core Results
1. **Suboptimality Gap & Dynamic Regret Conservation (`eq:gap`, `eq:regret`):** Exact rational checks on $\operatorname{gap}_t(x) = \mu_t^\star - \mu_t(x) \ge 0$ and cumulative dynamic regret $\operatorname{Reg}_T = \sum_{t=1}^T \operatorname{gap}_t(X_t)$ monotonicity & shift invariance.
2. **Spatial Lipschitz & IW Gap Estimator Identities (`eq:spatial`, `eq:supp-iw-estimator`):** Exact verification that $|\mu_t(x) - \mu_t(y)| \le |x - y|$ preserves $\operatorname{gap}_t$ bounds and inverse-probability mean differences satisfy unbiased difference expectation cleanly.
