# Sweep #22641 — Multiple root cause discovery via iterative residual screening (`arXiv:2612.10815`, Cycle #2409)

- **Date:** 2026-12-09
- **Paper:** *Multiple root cause discovery via iterative residual screening*, `arXiv:2612.10815` (`Multiple Root-Cause Discovery & Cholesky Equi-Residuals (stat.ME, cs.LG)`)
- **Contribution:** [#20535 — `contributions/2026-12-09_root_cause_cholesky_residual/NOTE.md`](../contributions/2026-12-09_root_cause_cholesky_residual/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22231` | **Verifier SHA-256:** `043d50a752dbbf6a4e4dc0855c0a1125021a15f5cd81b4bf6b25ac53cc8d781f`
- **Verification:** **CLEAN PASS** — `python -W error verify_root_cause_cholesky_residual.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RootCauseCholeskyResidual.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Cholesky equi-residual invariance, dual root-cause peeling recovery, and precision-weighted norm checks
- Formalized 20 Init-only Lean 4.36.0 theorems including screenRes_exact_peel, grandMean2_peel, and resEnergy2_peeled_zero_child (ALL_ZERO_BAD)
