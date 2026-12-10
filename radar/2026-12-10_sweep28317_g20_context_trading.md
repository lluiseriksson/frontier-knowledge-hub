# Sweep #28317 — Context Trading in the G20 Context (`arXiv:2612.08823`, Cycle #3191)

- **Date:** 2026-12-10
- **Paper:** *Context Trading in the G20 Context*, `arXiv:2612.08823` (`Trading and Market Microstructure (q-fin.TR)`)
- **Contribution:** [#25446 — `contributions/2026-12-10_g20_context_trading/NOTE.md`](../contributions/2026-12-10_g20_context_trading/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28222` | **Verifier SHA-256:** `a2d7b1999c05ca02efc9be0c0341f784dc2c63c8b4ad901e1fbe7e1c8e5223f7`
- **Verification:** **CLEAN PASS** — `python -W error verify_g20_context_trading.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true G20ContextTrading.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multilateral barter equilibrium suites confirming exact Walras conservation sum p_s LHS_s == sum p_s psi_s across general and unit prices
- Formalized 20 Init-only Lean 4.36.0 theorems including bilateral_export_import_balance, zero_sum_net_trade_balance, and supply_ceiling_trans (ALL_ZERO_BAD)
