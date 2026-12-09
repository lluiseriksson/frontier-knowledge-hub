# Debt Overhang versus Liquidity: Equilibrium Transitions in Heterogeneous-Agent Economies (`arXiv:2612.10055`)

- **Cycle:** `#2717` | **Contrib:** `#22322` | **Sweep:** `#24728`
- **Opportunity ID:** `OPP-2026-12-09-24633`
- **Domain:** `Theoretical Economics, Heterogeneous-Agent Debt Overhang & Liquidity (econ.TH)`
- **Python Verifier (`-W error`):** [`verify_debt_overhang_liquidity.py`](./verify_debt_overhang_liquidity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5680fe57374e8776b6d5bb94424fa9531b216d7890c50a73f7f3e08e0001b999`
- **Lean 4.36.0 Module:** [`lean/DebtOverhangLiquidityTransitions.lean`](./lean/DebtOverhangLiquidityTransitions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies gross asset/debt parity W^+(0) = W^-(0) under mean-zero clearing, rate ceiling r_c = y_1/|a_-|, and log-Euler wealth transition.

- Verified 3 exact-Q suites covering 4 mean-zero asset distributions, 9 rate-ceiling invariant bands r_high < r_c, and 12 exact log-Euler paths
- Formalized 20 Init-only Lean 4.36.0 theorems including mean_zero_three_agent_balance, debtFloorGap_cleared_invariant_band, and aggregate_net_wealth_zero_of_clearing (ALL_ZERO_BAD)
