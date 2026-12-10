# Sweep #29870 — Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode (`arXiv:2612.15434`, Cycle #3409)

- **Date:** 2026-12-10
- **Paper:** *Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode*, `arXiv:2612.15434` (`Software Engineering (cs.SE)`)
- **Contribution:** [#26779 — `contributions/2026-12-10_coding_agent_cost_pitfalls/NOTE.md`](../contributions/2026-12-10_coding_agent_cost_pitfalls/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29775` | **Verifier SHA-256:** `008f6bf573ad1164d871a37e5a7143af69672da3c30005a4e9a939d9ec444cd7`
- **Verification:** **CLEAN PASS** — `python -W error verify_coding_agent_cost_pitfalls.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CodingAgentCostPitfalls.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q agent-cost benchmark suites confirming 101% per-solved-task amplification (46 vs 60 of 62 solved), cache-discount sign reversal, and 6-model Holm-Bonferroni monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including cost_per_solved_exceeds_double, cache_discount_flips_sign_exact, and holm_bonferroni_strict_step (ALL_ZERO_BAD)
