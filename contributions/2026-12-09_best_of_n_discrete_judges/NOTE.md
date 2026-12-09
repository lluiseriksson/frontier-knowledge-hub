# Best-of-N Selection with Discrete Judges: Exact Analysis and Rubric Design (`arXiv:2612.10757`)

- **Cycle:** `#2441` | **Contrib:** `#20567` | **Sweep:** `#22673`
- **Opportunity ID:** `OPP-2026-12-09-22263`
- **Domain:** `Best-of-N Discrete Judge Selection & Rubric Ceilings (stat.ML, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_best_of_n_discrete_judges.py`](./verify_best_of_n_discrete_judges.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4098c2706de7674de50e87d8ace21a8c119be243fb5ae5c52e3f0c5ed3123500`
- **Lean 4.36.0 Module:** [`lean/BestOfNDiscreteJudges.lean`](./lean/BestOfNDiscreteJudges.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact discrete order-statistic Abel summation identity, [mu_0, mu_M] enclosure, and (1 - q)^N convergence ceiling.

- Verified 3 exact-Q discrete Abel summation, geometric ceiling rate (1 - q)^N, and convex dominance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including abel3_identity, exp_q3_ceiling_gap_bound, and exp_q3_le_top (ALL_ZERO_BAD)
