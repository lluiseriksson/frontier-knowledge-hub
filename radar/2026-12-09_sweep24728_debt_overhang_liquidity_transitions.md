# Sweep #24728 — Debt Overhang versus Liquidity: Equilibrium Transitions in Heterogeneous-Agent Economies (`arXiv:2612.10055`, Cycle #2717)

- **Date:** 2026-12-09
- **Paper:** *Debt Overhang versus Liquidity: Equilibrium Transitions in Heterogeneous-Agent Economies*, `arXiv:2612.10055` (`Theoretical Economics, Heterogeneous-Agent Debt Overhang & Liquidity (econ.TH)`)
- **Contribution:** [#22322 — `contributions/2026-12-09_debt_overhang_liquidity_transitions/NOTE.md`](../contributions/2026-12-09_debt_overhang_liquidity_transitions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24633` | **Verifier SHA-256:** `5680fe57374e8776b6d5bb94424fa9531b216d7890c50a73f7f3e08e0001b999`
- **Verification:** **CLEAN PASS** — `python -W error verify_debt_overhang_liquidity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DebtOverhangLiquidityTransitions.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 4 mean-zero asset distributions, 9 rate-ceiling invariant bands r_high < r_c, and 12 exact log-Euler paths
- Formalized 20 Init-only Lean 4.36.0 theorems including mean_zero_three_agent_balance, debtFloorGap_cleared_invariant_band, and aggregate_net_wealth_zero_of_clearing (ALL_ZERO_BAD)
