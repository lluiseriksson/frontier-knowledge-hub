# Sweep #28381 — Stand-By Transactions: A Counter-Side to Priority Gas Auctions on Arbitrum One (`arXiv:2612.08631`, Cycle #3255)

- **Date:** 2026-12-10
- **Paper:** *Stand-By Transactions: A Counter-Side to Priority Gas Auctions on Arbitrum One*, `arXiv:2612.08631` (`Game Theory / Cryptography (cs.GT; cs.CR)`)
- **Contribution:** [#25510 — `contributions/2026-12-10_arbitrum_standby_gas/NOTE.md`](../contributions/2026-12-10_arbitrum_standby_gas/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28286` | **Verifier SHA-256:** `fc790612030a630323cdb9af3786002b2d9ae65d47d5176aa43c704b0c4b58aa`
- **Verification:** **CLEAN PASS** — `python -W error verify_arbitrum_standby_gas.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ArbitrumStandbyGas.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q blockchain gas-auction suites confirming backlog monotonicity B_all=[0..19] >= B_O=[0..2], sliding quota bound 40, and 6-bucket fee monotonicity 11/20
- Formalized 20 Init-only Lean 4.36.0 theorems including metering_all_monotone_step, quota_sum_conservation, and standby_slack_decrease (ALL_ZERO_BAD)
