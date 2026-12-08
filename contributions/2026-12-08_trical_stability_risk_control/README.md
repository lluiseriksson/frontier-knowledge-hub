# Cycle #2181 — TriCal Joint Risk-Controlled Cost & Smooth Penalty Bounds (`arXiv:2612.11321`)

- **Paper:** Zijun Jia, Yiyao Qian, Tianyi Zhou, Diyin Tang, Jinsong Yu, Zhiyuan Wang, *TriCal: Joint Risk-Controlled Calibration of Sampling and Prediction Sets for Open-Ended Language Generation*, [`arXiv:2612.11321`](https://arxiv.org/abs/2612.11321) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_trical_stability_risk_control.py`](./verify_trical_stability_risk_control.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/TricalStabilityRiskControl.lean`](./lean/TricalStabilityRiskControl.lean)

## Verified Core Results
1. **Conformal Smooth Cluster Score (`eq:smooth_score`):** Exact rational checks on $S_M(c) = 1 - \frac{1}{M}\sum_{k=1}^M \max(0, \mathrm{sim}(y_{\mathrm{rep}}(c), G_k)) \in [0, 1]$ monotonicity and unit boundedness for $\mathrm{sim} \le 1$.
2. **Joint Sampling-Set Cost Objective (`eq:jcost`, `thm:crcc`):** Exact verification of $J_\beta(M, \tau) = M + \beta\,\mathbb{E}[|\mathcal{C}_{M,\tau}|] \ge M$ and leave-one-out stability risk gap $\Delta(t)$.
