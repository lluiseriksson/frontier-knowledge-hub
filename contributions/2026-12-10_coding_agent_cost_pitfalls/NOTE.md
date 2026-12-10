# Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode (`arXiv:2612.15434`)

- **Cycle:** `#3409` | **Contrib:** `#26779` | **Sweep:** `#29870`
- **Opportunity ID:** `OPP-2026-12-10-29775`
- **Domain:** `Software Engineering (cs.SE)`
- **Python Verifier (`-W error`):** [`verify_coding_agent_cost_pitfalls.py`](./verify_coding_agent_cost_pitfalls.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=008f6bf573ad1164d871a37e5a7143af69672da3c30005a4e9a939d9ec444cd7`
- **Lean 4.36.0 Module:** [`CodingAgentCostPitfalls.lean`](./CodingAgentCostPitfalls.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact solved-rate cost amplification (154/100)*(60/46) = 231/115 > 2 (+100.87% -> 101% dearer per solved task vs 54% per task, Pitfall 5), cache-accounting sign reversal vs uncached token volume (Pitfall 1 & 2, 3.4x breakpoint factor), and 8,520-cell Holm-Bonferroni threshold ordering.

- Verified 3 exact-Q agent-cost benchmark suites confirming 101% per-solved-task amplification (46 vs 60 of 62 solved), cache-discount sign reversal, and 6-model Holm-Bonferroni monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including cost_per_solved_exceeds_double, cache_discount_flips_sign_exact, and holm_bonferroni_strict_step (ALL_ZERO_BAD)
