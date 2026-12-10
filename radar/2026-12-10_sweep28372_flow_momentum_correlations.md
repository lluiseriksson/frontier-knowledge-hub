# Sweep #28372 — New Insights Into Flow-Momentum Correlations in p-p Collisions by Characterising Correlation Distribution (`arXiv:2612.08667`, Cycle #3246)

- **Date:** 2026-12-10
- **Paper:** *New Insights Into Flow-Momentum Correlations in p-p Collisions by Characterising Correlation Distribution*, `arXiv:2612.08667` (`Nuclear Theory / HEP Experiment (nucl-th; hep-ex)`)
- **Contribution:** [#25501 — `contributions/2026-12-10_flow_momentum_correlations/NOTE.md`](../contributions/2026-12-10_flow_momentum_correlations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28277` | **Verifier SHA-256:** `11b7860cdc74cf47b4c48c09ba59939b1ec4662b005bee161a17a917f726d997`
- **Verification:** **CLEAN PASS** — `python -W error verify_flow_momentum_correlations.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FlowMomentumCorrelations.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q heavy-ion/p-p correlation suites confirming exact zero-marginal residuals, covariance shift identity 47/50, and discrete transverse momentum centering
- Formalized 20 Init-only Lean 4.36.0 theorems including delta_p_marginal_zero, cauchy_schwarz_two_term_nonneg, and variance_weighted_term_nonneg (ALL_ZERO_BAD)
