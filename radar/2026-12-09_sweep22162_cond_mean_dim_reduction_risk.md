# Sweep #22162 — Population Theory for Conditional-Mean Dimension Reduction under Invariant Radon Domination (`arXiv:2612.10869`, Cycle #2375)

- **Date:** 2026-12-09
- **Paper:** *Population Theory for Conditional-Mean Dimension Reduction under Invariant Radon Domination*, `arXiv:2612.10869` (`Conditional-Mean Sufficient Dimension Reduction & L2 Risk (math.ST)`)
- **Contribution:** [#20111 — `contributions/2026-12-09_cond_mean_dim_reduction_risk/NOTE.md`](../contributions/2026-12-09_cond_mean_dim_reduction_risk/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22192` | **Verifier SHA-256:** `b378f151a1857a8069258995c222d1518249101d6e1329b4332aa67248232cba`
- **Verification:** **CLEAN PASS** — `python -W error verify_cond_mean_dim_reduction_risk.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CondMeanDimReductionRisk.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q conditional-mean Pythagorean risk, Bayes attainment, and Radon mixture variance decomposition checks
- Formalized 20 Init-only Lean 4.36.0 theorems including sqErr2_decompose, sqErr2_bayes_lower_bound, and clusterVarScaled_twice_bayes (ALL_ZERO_BAD)
