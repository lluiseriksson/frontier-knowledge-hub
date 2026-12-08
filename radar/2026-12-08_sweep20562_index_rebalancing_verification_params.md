# Sweep #20562 — Forecasting Index Rebalancing with Private Inventories (`arXiv:2612.11507`, Cycle #2110)

- **Date:** 2026-12-08
- **Paper:** *Forecasting Index Rebalancing with Private Inventories*, `arXiv:2612.11507` (`Index Rebalancing Equilibrium & Stochastic Games (q-fin.MF, math.OC)`)
- **Contribution:** [#18776 — `contributions/2026-12-08_index_rebalancing_verification_params/NOTE.md`](../contributions/2026-12-08_index_rebalancing_verification_params/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20592` | **Verifier SHA-256:** `67f4ddb07429d6704c597288d9607a5d5e2b6eefd61f692cfc720e90a59e528c`
- **Verification:** **CLEAN PASS** — `python -W error verify_index_rebalancing_verification_params.py` -> `CHECKS=7`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IndexRebalancingVerificationParams.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 7 exact-Q equilibrium coefficient pipelines, separation recovery identities, and Sturm sign changes for critical roots rho_0 and rho_c
- Formalized 20 Init-only Lean 4.36.0 theorems including psiVal_root_sign, sepOrder_recover, and mDiff_nonneg (ALL_ZERO_BAD)
