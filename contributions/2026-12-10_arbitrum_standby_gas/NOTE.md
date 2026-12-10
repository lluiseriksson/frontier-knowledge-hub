# Stand-By Transactions: A Counter-Side to Priority Gas Auctions on Arbitrum One (`arXiv:2612.08631`)

- **Cycle:** `#3255` | **Contrib:** `#25510` | **Sweep:** `#28381`
- **Opportunity ID:** `OPP-2026-12-10-28286`
- **Domain:** `Game Theory / Cryptography (cs.GT; cs.CR)`
- **Python Verifier (`-W error`):** [`verify_arbitrum_standby_gas.py`](./verify_arbitrum_standby_gas.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fc790612030a630323cdb9af3786002b2d9ae65d47d5176aa43c704b0c4b58aa`
- **Lean 4.36.0 Module:** [`ArbitrumStandbyGas.lean`](./ArbitrumStandbyGas.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies M3 normal-gas metering vs all-gas backlog monotonicity B_all >= B_O (prop:camps, eq:backlog), sliding-window gas quota conservation O + P <= S_k W_k = 40 (lem:quota, cor:margin), and 6-bucket base-fee exponent ordering arg = 11/20 (eq:fee).

- Verified 3 exact-Q blockchain gas-auction suites confirming backlog monotonicity B_all=[0..19] >= B_O=[0..2], sliding quota bound 40, and 6-bucket fee monotonicity 11/20
- Formalized 20 Init-only Lean 4.36.0 theorems including metering_all_monotone_step, quota_sum_conservation, and standby_slack_decrease (ALL_ZERO_BAD)
