# Does world economic growth add wealth? A ledger of the market, nature, the future and knowledge (`arXiv:2612.09593`)

- **Cycle:** `#2891` | **Contrib:** `#23656` | **Sweep:** `#26237`
- **Opportunity ID:** `OPP-2026-12-10-26142`
- **Domain:** `Macroeconomics & Sustainable Growth Accounting (econ.GN)`
- **Python Verifier (`-W error`):** [`verify_wealth_ledger.py`](./verify_wealth_ledger.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=403b609ecb9631d4008b67bcc35ddd4eddb50d4a4c12fbf837c332e2c17e6c20`
- **Lean 4.36.0 Module:** [`WorldGrowthWealthLedger.lean`](./WorldGrowthWealthLedger.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies productivity residual splitting g(A_t) = g(TFP_t) - gamma*(g(E_t) - g(X_t)), directional monotonicity S-cor:sign, Arrow wealth-ledger conservation, shadow price p* = M/G, and balanced R&D perpetual inventory.

- Verified 3 exact-Q suites covering gamma-elasticity monotonicity flips across g_E < g_X vs g_E > g_X, wealth ledger shares (dw=95), and balanced R&D steady-state stock
- Formalized 20 Init-only Lean 4.36.0 theorems including prod_res_rises_when_e_slower, prod_res_falls_when_e_faster, and rd_perpetual_inventory_balanced (ALL_ZERO_BAD)
