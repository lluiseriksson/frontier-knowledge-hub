# Sweep #30415 — Intervened partial replay for multi-turn agent trajectory repair (`arXiv:2612.17271`, Cycle #3509)

- **Date:** 2026-12-11
- **Paper:** *Intervened partial replay for multi-turn agent trajectory repair*, `arXiv:2612.17271` (`Artificial Intelligence (cs.AI); Computation and Language (cs.CL); Multiagent Systems (cs.MA)`)
- **Contribution:** [#27264 — `contributions/2026-12-11_intervened_partial_replay_agent_repair/NOTE.md`](../contributions/2026-12-11_intervened_partial_replay_agent_repair/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30320` | **Verifier SHA-256:** `2280f1645ffa81013b7e346e6a707ff25dc9136a3ed77bc33ffa0e9ac1cc8165`
- **Verification:** **CLEAN PASS** — `python -W error verify_intervened_partial_replay_agent_repair.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IntervenedPartialReplayAgentRepair.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q agent-repair suites confirming survival-curve monotonicity, trajectory split conservation, and exact Best-of-N call reduction (eq:ncall)
- Formalized 20 Init-only Lean 4.36.0 theorems including partial_replay_cost_savings, trajectory_prefix_suffix_split, and partial_replay_cheaper_than_full (ALL_ZERO_BAD)
