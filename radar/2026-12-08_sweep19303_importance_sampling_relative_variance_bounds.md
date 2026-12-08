# Sweep #19303 — Non-Asymptotic Contamination Lower Bounds for Relative Variance Estimation (`arXiv:2612.08027`, Cycle #1741)

- **Date:** 2026-12-08
- **Paper:** *Finite-Sample Lower Bounds for Estimating the Relative Variance in Importance Sampling*, `arXiv:2612.08027` (`Monte Carlo Methods, Statistics & Importance Sampling Lower Bounds (stat.CO, math.ST)`)
- **Contribution:** [#17912 — `contributions/2026-12-08_importance_sampling_relative_variance_bounds/NOTE.md`](../contributions/2026-12-08_importance_sampling_relative_variance_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19333` | **Lemma ID:** `LEM-2026-12-08-333317100`
- **Verification:** **CLEAN PASS** — python -W error verify_importance_sampling_relative_variance_bounds.py -> CHECKS=61/61, OVERALL: ALL PASS; lean -DwarningAsError=true ImportanceSamplingRelativeVarianceBounds.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `0b9e62b8a96a32fc01caf538a7850cf426fa216e49236d3ceebac88d3f1cf03a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Theorem thm_1 clean-event probability lower bound Pr_{nu_0}{U >= V(nu_eps)} >= 1 - eta/(1-eps)^m and mixture variance explosion for contaminated [0,B] distributions
Verified Corollary cor:sample_size exact rational threshold (9/10)^28 <= 1/18 < (9/10)^27 (m >= 28) at eps=1/10, eta=1/20, beta=1/10 plus Cauchy-Schwarz V(nu) >= 0
Formalized clean-event probability positivity, exact threshold powers m=27 vs m=28, constructive 2-point Cauchy-Schwarz, and mixture second-moment bounds across 20 Lean 4.36.0 theorems
