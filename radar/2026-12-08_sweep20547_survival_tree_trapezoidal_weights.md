# Sweep #20547 — Learning One Decision Tree Across Survival Prediction Horizons (`arXiv:2612.11676`, Cycle #2095)

- **Date:** 2026-12-08
- **Paper:** *Learning One Decision Tree Across Survival Prediction Horizons*, `arXiv:2612.11676` (`Survival Analysis Trees & Quadrature Weights (cs.LG)`)
- **Contribution:** [#18761 — `contributions/2026-12-08_survival_tree_trapezoidal_weights/NOTE.md`](../contributions/2026-12-08_survival_tree_trapezoidal_weights/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20577` | **Verifier SHA-256:** `fea86ff43117c9cfd5abbf6a53d5f04698550e4ea740afa9a2f6f0bce44ea071`
- **Verification:** **CLEAN PASS** — `python -W error verify_survival_tree_trapezoidal_weights.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SurvivalTreeTrapezoidalWeights.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q multi-horizon trapezoidal weight partitions and closed-form optimal leaf Brier residuals
- Formalized 20 Init-only Lean 4.36.0 theorems including trapNum3_telescope, leafBrierGap_symm, and leafBrierGap_factor (ALL_ZERO_BAD)
