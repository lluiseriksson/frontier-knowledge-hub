# Context Trading in the G20 Context (`arXiv:2612.08823`)

- **Cycle:** `#3191` | **Contrib:** `#25446` | **Sweep:** `#28317`
- **Opportunity ID:** `OPP-2026-12-10-28222`
- **Domain:** `Trading and Market Microstructure (q-fin.TR)`
- **Python Verifier (`-W error`):** [`verify_g20_context_trading.py`](./verify_g20_context_trading.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a2d7b1999c05ca02efc9be0c0341f784dc2c63c8b4ad901e1fbe7e1c8e5223f7`
- **Lean 4.36.0 Module:** [`G20ContextTrading.lean`](./G20ContextTrading.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies multilateral context-trading balance equations c^1_{sk}, b^1_{sk}, supply psi_s^1 eq 1-3, Walras revenue conservation eq 4/7, and normalized unit-price clearing eq 5/7.

- Verified 3 exact-Q multilateral barter equilibrium suites confirming exact Walras conservation sum p_s LHS_s == sum p_s psi_s across general and unit prices
- Formalized 20 Init-only Lean 4.36.0 theorems including bilateral_export_import_balance, zero_sum_net_trade_balance, and supply_ceiling_trans (ALL_ZERO_BAD)
