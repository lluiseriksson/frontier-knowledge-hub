# Sweep #20570 — Adaptive Continuum-Armed Bandits under Hölder Gap Drift (`arXiv:2612.11488`, Cycle #2118)

- **Date:** 2026-12-08
- **Paper:** *Adaptive Continuum-Armed Bandits under Hölder Gap Drift*, `arXiv:2612.11488` (`Continuum-Armed Bandits & Non-Stationary Regret (cs.LG, cs.AI)`)
- **Contribution:** [#18784 — `contributions/2026-12-08_holder_bandit_gap_drift_regret/NOTE.md`](../contributions/2026-12-08_holder_bandit_gap_drift_regret/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20600` | **Verifier SHA-256:** `2a21709b52b96d6b340338f3042216a810ccd9b8fdcf0edd934cda6f8b20810d`
- **Verification:** **CLEAN PASS** — `python -W error verify_holder_bandit_gap_drift_regret.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HolderBanditGapDriftRegret.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q non-stationary 1-Lipschitz reward grids and inverse-probability bin difference unbiasedness
- Formalized 20 Init-only Lean 4.36.0 theorems including gapVal_shift, absDiff_symm, and iwDiff_telescope (ALL_ZERO_BAD)
