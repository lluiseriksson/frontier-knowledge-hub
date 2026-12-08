# Adaptive Continuum-Armed Bandits under Hölder Gap Drift (`arXiv:2612.11488`)

- **Cycle:** `#2118` | **Contrib:** `#18784` | **Sweep:** `#20570`
- **Opportunity ID:** `OPP-2026-12-08-20600`
- **Domain:** `Continuum-Armed Bandits & Non-Stationary Regret (cs.LG, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_holder_bandit_gap_drift_regret.py`](./verify_holder_bandit_gap_drift_regret.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=2a21709b52b96d6b340338f3042216a810ccd9b8fdcf0edd934cda6f8b20810d`
- **Lean 4.36.0 Module:** [`lean/HolderBanditGapDriftRegret.lean`](./lean/HolderBanditGapDriftRegret.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies nonnegative dynamic regret increments gap_t(x) = mu_t* - mu_t(x) >= 0, 1-Lipschitz spatial distance bounds, and IW estimator telescoping.

- Verified 4 exact-Q non-stationary 1-Lipschitz reward grids and inverse-probability bin difference unbiasedness
- Formalized 20 Init-only Lean 4.36.0 theorems including gapVal_shift, absDiff_symm, and iwDiff_telescope (ALL_ZERO_BAD)
