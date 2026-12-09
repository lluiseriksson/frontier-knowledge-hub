# Bounds on Trading Exposure in Event Contracts: Position Limits, Accountability Levels, and Incentives to Influence Outcomes (`arXiv:2612.10349`)

- **Cycle:** `#2607` | **Contrib:** `#21497` | **Sweep:** `#23728`
- **Opportunity ID:** `OPP-2026-12-09-23633`
- **Domain:** `Quantitative Finance & Market Microstructure (q-fin.TR)`
- **Python Verifier (`-W error`):** [`verify_event_contract_exposure_bounds.py`](./verify_event_contract_exposure_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d02ca8ff65cf349c5928128b5d413ff2bc50daeed96753a51f601fdadbe731b9`
- **Lean 4.36.0 Module:** [`lean/EventContractExposureBounds.lean`](./lean/EventContractExposureBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies optimal exposure limits L* = B*tau/(1-tau), N* = B/(1-tau) parity N* - L* = B, screening payoffs U_Y/U_N, and inventory chain.

- Verified 3 exact-Q exposure limit identities (N**(1-tau)=B), complementary payoff equality (9/2), and bounded jump sandwich checks
- Formalized 20 Init-only Lean 4.36.0 theorems including limit_gap_equals_budget, exposure_capped_by_target, and complementary_exposure_sum (ALL_ZERO_BAD)
