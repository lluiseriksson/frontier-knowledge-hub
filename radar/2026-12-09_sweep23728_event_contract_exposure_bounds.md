# Sweep #23728 — Bounds on Trading Exposure in Event Contracts: Position Limits, Accountability Levels, and Incentives to Influence Outcomes (`arXiv:2612.10349`, Cycle #2607)

- **Date:** 2026-12-09
- **Paper:** *Bounds on Trading Exposure in Event Contracts: Position Limits, Accountability Levels, and Incentives to Influence Outcomes*, `arXiv:2612.10349` (`Quantitative Finance & Market Microstructure (q-fin.TR)`)
- **Contribution:** [#21497 — `contributions/2026-12-09_event_contract_exposure_bounds/NOTE.md`](../contributions/2026-12-09_event_contract_exposure_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23633` | **Verifier SHA-256:** `d02ca8ff65cf349c5928128b5d413ff2bc50daeed96753a51f601fdadbe731b9`
- **Verification:** **CLEAN PASS** — `python -W error verify_event_contract_exposure_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EventContractExposureBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q exposure limit identities (N**(1-tau)=B), complementary payoff equality (9/2), and bounded jump sandwich checks
- Formalized 20 Init-only Lean 4.36.0 theorems including limit_gap_equals_budget, exposure_capped_by_target, and complementary_exposure_sum (ALL_ZERO_BAD)
