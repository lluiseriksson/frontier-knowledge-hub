# Sweep #28871 — The Price of Local Stopping in Distributed Mean Estimation (`arXiv:2612.08471`, Cycle #3300)

- **Date:** 2026-12-10
- **Paper:** *The Price of Local Stopping in Distributed Mean Estimation*, `arXiv:2612.08471` (`Statistics Theory / Machine Learning (cs.LG; math.ST; stat.ML)`)
- **Contribution:** [#25885 — `contributions/2026-12-10_local_stopping_mean_estimation/NOTE.md`](../contributions/2026-12-10_local_stopping_mean_estimation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28776` | **Verifier SHA-256:** `22849f2f2143aa79c9c888510da0439f2d5e9cd237d17c9bf6b70c9515e88fb6`
- **Verification:** **CLEAN PASS** — `python -W error verify_local_stopping_mean_estimation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LocalStoppingMeanEstimation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q distributed estimation suites confirming isolated vs barrier stopping multiplicity, pointwise/directed sample complexity lower bounds, and matched-shared gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including isolated_lb_scaled, directed_lb_scaled, and matched_advantage_nonneg (ALL_ZERO_BAD)
