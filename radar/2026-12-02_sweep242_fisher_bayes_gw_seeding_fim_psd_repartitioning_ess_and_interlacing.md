# Sweep #242 — Fisher and Bayes: Accelerated Gravitational-Wave Inference (`arXiv:2611.37229`)

- **Date (UTC):** 2026-12-02T06:18:49Z
- **Original authors:** Gregory Ashton & Michael J. Williams ([arXiv:2611.37229](https://arxiv.org/abs/2611.37229))
- **Contribution:** `contributions/2026-12-02_fisher-bayes-gw-seeding-fim-gram-psd-repartitioning-kl-ess-bounds-and-diagonal-interlacing` (#221)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 766c8d9a64800da7`; Lean 4.36.0 `7/7`, `0 Classical.choice`, `1` axiom-free):**
  - All-frequency Gram positive-semidefiniteness of the FIM $\mathbf{\Gamma} = J^T W J$ vs observed-Hessian indefiniteness barrier.
  - Exact posterior-repartitioning evidence invariance, missed-mode KL penalty (quantifying Sec. 2.5.4 slowdown), and exact rejection-sampling acceptance identity $M P_{\mathrm{acc}} = \mathcal{Z}$.
  - All-$N$ list-inductive tempered-SMC ESS bounds $1/N \le \mathrm{ESS}(w)/N \le 1$, schedule monotonicity, and diagonal-truncation determinant inflation $1/(1-\rho^2)$ + minor-axis interlacing $\lambda_{\min} < \min(\sigma_1^2, \sigma_2^2)$.
