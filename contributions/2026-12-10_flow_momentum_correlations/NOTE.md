# New Insights Into Flow-Momentum Correlations in p-p Collisions by Characterising Correlation Distribution (`arXiv:2612.08667`)

- **Cycle:** `#3246` | **Contrib:** `#25501` | **Sweep:** `#28372`
- **Opportunity ID:** `OPP-2026-12-10-28277`
- **Domain:** `Nuclear Theory / HEP Experiment (nucl-th; hep-ex)`
- **Python Verifier (`-W error`):** [`verify_flow_momentum_correlations.py`](./verify_flow_momentum_correlations.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=11b7860cdc74cf47b4c48c09ba59939b1ec4662b005bee161a17a917f726d997`
- **Lean 4.36.0 Module:** [`FlowMomentumCorrelations.lean`](./FlowMomentumCorrelations.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies correlation density residual zero-marginal sum Delta P = P - P_x P_y, conditional first-moment shift identity cov(x, y) = E[xy] - E[x]E[y] = 47/50 with Cauchy-Schwarz variance bound, and event-wise transverse momentum centering (eq:mpt).

- Verified 3 exact-Q heavy-ion/p-p correlation suites confirming exact zero-marginal residuals, covariance shift identity 47/50, and discrete transverse momentum centering
- Formalized 20 Init-only Lean 4.36.0 theorems including delta_p_marginal_zero, cauchy_schwarz_two_term_nonneg, and variance_weighted_term_nonneg (ALL_ZERO_BAD)
