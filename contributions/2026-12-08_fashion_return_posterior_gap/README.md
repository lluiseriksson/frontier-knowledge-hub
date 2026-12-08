# Cycle #2158 — Bayesian Posterior Calibration Decomposition & Capacity Reserve (`arXiv:2612.11398`)

- **Paper:** Khosroparviz Naderivarandi, Amin Ahmadi Digehsara, Milad Elyasi, Siamak Naderi, *The Value of Inspecting Fashion Returns: Scarce Capacity, Seasonality, and Imperfect Forecasts*, [`arXiv:2612.11398`](https://arxiv.org/abs/2612.11398) (`math.OC`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_fashion_return_posterior_gap.py`](./verify_fashion_return_posterior_gap.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/FashionReturnPosteriorGap.lean`](./lean/FashionReturnPosteriorGap.lean)

## Verified Core Results
1. **Posterior Estimation vs. Calibration Decomposition (`eq:info_errors`, `eq:info_decomposition`):** Exact rational checks on Bayes posterior updates $p_{tr}(q) \in \Delta(\mathcal{Q})$ and $\ell_1$ triangle bound $\|p - \hat p\|_1 \le \|p - m(\hat p)\|_1 + \|m(\hat p) - \hat p\|_1$.
2. **Inspection Margin & Reserve Cap (`Appendix.tex`):** Exact verification of $u_x = \min\{\tfrac{9}{10} \min_q p_x(q),\; \tfrac{9}{20}(p_x^{(1)} - p_x^{(2)})\} \ge 0$ positivity across quality distributions.
