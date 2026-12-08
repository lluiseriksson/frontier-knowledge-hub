# Learning One Decision Tree Across Survival Prediction Horizons (`arXiv:2612.11676`)

- **Cycle:** `#2095` | **Contrib:** `#18761` | **Sweep:** `#20547`
- **Opportunity ID:** `OPP-2026-12-08-20577`
- **Domain:** `Survival Analysis Trees & Quadrature Weights (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_survival_tree_trapezoidal_weights.py`](./verify_survival_tree_trapezoidal_weights.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=fea86ff43117c9cfd5abbf6a53d5f04698550e4ea740afa9a2f6f0bce44ea071`
- **Lean 4.36.0 Module:** [`lean/SurvivalTreeTrapezoidalWeights.lean`](./lean/SurvivalTreeTrapezoidalWeights.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies multi-horizon trapezoidal weight conservation sum alpha_k = 1 and closed-form optimal leaf Brier residual R - R^2/W >= 0.

- Verified 4 exact-Q multi-horizon trapezoidal weight partitions and closed-form optimal leaf Brier residuals
- Formalized 20 Init-only Lean 4.36.0 theorems including trapNum3_telescope, leafBrierGap_symm, and leafBrierGap_factor (ALL_ZERO_BAD)
