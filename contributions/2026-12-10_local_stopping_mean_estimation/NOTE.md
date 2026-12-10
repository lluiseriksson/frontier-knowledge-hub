# The Price of Local Stopping in Distributed Mean Estimation (`arXiv:2612.08471`)

- **Cycle:** `#3300` | **Contrib:** `#25885` | **Sweep:** `#28871`
- **Opportunity ID:** `OPP-2026-12-10-28776`
- **Domain:** `Statistics Theory / Machine Learning (cs.LG; math.ST; stat.ML)`
- **Python Verifier (`-W error`):** [`verify_local_stopping_mean_estimation.py`](./verify_local_stopping_mean_estimation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=22849f2f2143aa79c9c888510da0439f2d5e9cd237d17c9bf6b70c9515e88fb6`
- **Lean 4.36.0 Module:** [`LocalStoppingMeanEstimation.lean`](./LocalStoppingMeanEstimation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact isolated vs barrier stopping sample counts (eq:exact_basic_counts), pointwise isolated lower bound 117/20 = (3m/160w)(lambda+H) and directed feedback lower bound 63/40 (thm:isolated_pointwise, thm:directed_feedback), and shared vs matched sample gap 32 > 0.

- Verified 3 exact-Q distributed estimation suites confirming isolated vs barrier stopping multiplicity, pointwise/directed sample complexity lower bounds, and matched-shared gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including isolated_lb_scaled, directed_lb_scaled, and matched_advantage_nonneg (ALL_ZERO_BAD)
