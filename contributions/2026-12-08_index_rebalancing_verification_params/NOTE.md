# Forecasting Index Rebalancing with Private Inventories (`arXiv:2612.11507`)

- **Cycle:** `#2110` | **Contrib:** `#18776` | **Sweep:** `#20562`
- **Opportunity ID:** `OPP-2026-12-08-20592`
- **Domain:** `Index Rebalancing Equilibrium & Stochastic Games (q-fin.MF, math.OC)`
- **Python Verifier (`-W error`):** [`verify_index_rebalancing_verification_params.py`](./verify_index_rebalancing_verification_params.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=67f4ddb07429d6704c597288d9607a5d5e2b6eefd61f692cfc720e90a59e528c`
- **Lean 4.36.0 Module:** [`lean/IndexRebalancingVerificationParams.lean`](./lean/IndexRebalancingVerificationParams.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies closed-form symmetric cost equilibrium parameters, separation recovery, and quadratic Sturm root brackets for rho_0 and rho_c.

- Verified 7 exact-Q equilibrium coefficient pipelines, separation recovery identities, and Sturm sign changes for critical roots rho_0 and rho_c
- Formalized 20 Init-only Lean 4.36.0 theorems including psiVal_root_sign, sepOrder_recover, and mDiff_nonneg (ALL_ZERO_BAD)
