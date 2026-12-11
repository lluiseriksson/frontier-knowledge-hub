# Intervened partial replay for multi-turn agent trajectory repair (`arXiv:2612.17271`)

- **Cycle:** `#3509` | **Contrib:** `#27264` | **Sweep:** `#30415`
- **Opportunity ID:** `OPP-2026-12-11-30320`
- **Domain:** `Artificial Intelligence (cs.AI); Computation and Language (cs.CL); Multiagent Systems (cs.MA)`
- **Python Verifier (`-W error`):** [`verify_intervened_partial_replay_agent_repair.py`](./verify_intervened_partial_replay_agent_repair.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2280f1645ffa81013b7e346e6a707ff25dc9136a3ed77bc33ffa0e9ac1cc8165`
- **Lean 4.36.0 Module:** [`IntervenedPartialReplayAgentRepair.lean`](./IntervenedPartialReplayAgentRepair.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies intervened partial replay reliability equations: survival-integral MTTF(T_-, T_+) <= T_+ - T_- (eq:mttf), Markov prefix/post-intervention factorization length conservation (k-1) + (T-k+1) = T (eq:intv), and Best-of-N call savings (N-1)*m*MTTF (eq:ncall).

- Verified 3 exact-Q agent-repair suites confirming survival-curve monotonicity, trajectory split conservation, and exact Best-of-N call reduction (eq:ncall)
- Formalized 20 Init-only Lean 4.36.0 theorems including partial_replay_cost_savings, trajectory_prefix_suffix_split, and partial_replay_cheaper_than_full (ALL_ZERO_BAD)
