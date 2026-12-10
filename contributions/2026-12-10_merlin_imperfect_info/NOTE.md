# MERLIN: A Benchmark for Adversarial Decision-Making under Imperfect Information (`arXiv:2612.09207`)

- **Cycle:** `#3044` | **Contrib:** `#24559` | **Sweep:** `#27280`
- **Opportunity ID:** `OPP-2026-12-10-27185`
- **Domain:** `Machine Learning & Imperfect-Information Games (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_merlin_benchmark.py`](./verify_merlin_benchmark.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2b7fa801194ded3dbb9cdfc8a41fd24ba0ffeecc7c7f716533eee7b0db7dbce9`
- **Lean 4.36.0 Module:** [`MERLINImperfectInfo.lean`](./MERLINImperfectInfo.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact MERLIN game-state cardinalities W = 8650, 120^3*C(121,2) = 12545280000, and D_RED = 42855840773023334400, masked belief dominance p_t(s) <= q_t(s), and autoregressive policy / PPO KL normalization.

- Verified 3 exact combinatorial/Q suites covering exact MERLIN state-space formulas, graph belief masking dominance, and policy product normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including merlin_blue_card_coef, belief_prop_step_monotone, and autoregressive_two_step_norm (ALL_ZERO_BAD)
