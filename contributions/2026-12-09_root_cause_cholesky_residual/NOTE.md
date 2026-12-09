# Multiple root cause discovery via iterative residual screening (`arXiv:2612.10815`)

- **Cycle:** `#2409` | **Contrib:** `#20535` | **Sweep:** `#22641`
- **Opportunity ID:** `OPP-2026-12-09-22231`
- **Domain:** `Multiple Root-Cause Discovery & Cholesky Equi-Residuals (stat.ME, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_root_cause_cholesky_residual.py`](./verify_root_cause_cholesky_residual.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=043d50a752dbbf6a4e4dc0855c0a1125021a15f5cd81b4bf6b25ac53cc8d781f`
- **Lean 4.36.0 Module:** [`lean/RootCauseCholeskyResidual.lean`](./lean/RootCauseCholeskyResidual.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies triangular Cholesky residual peeling (mu_k - sum_{j<k} B_{kj} mu_j) = delta_k and non-root residual annihilation.

- Verified 3 exact-Q Cholesky equi-residual invariance, dual root-cause peeling recovery, and precision-weighted norm checks
- Formalized 20 Init-only Lean 4.36.0 theorems including screenRes_exact_peel, grandMean2_peel, and resEnergy2_peeled_zero_child (ALL_ZERO_BAD)
