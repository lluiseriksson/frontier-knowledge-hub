# Sweep #27303 — When Options May Disappear: Robust Planning and Learning with Stochastic Action Sets (`arXiv:2612.09124`, Cycle #3067)

- **Date:** 2026-12-10
- **Paper:** *When Options May Disappear: Robust Planning and Learning with Stochastic Action Sets*, `arXiv:2612.09124` (`Optimization and Control & Artificial Intelligence (math.OC; cs.AI; cs.LG)`)
- **Contribution:** [#24582 — `contributions/2026-12-10_robust_stochastic_actions/NOTE.md`](../contributions/2026-12-10_robust_stochastic_actions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27208` | **Verifier SHA-256:** `beecf87af613aeb21be2ca5633f0c461f7c528a13f501edb9cc3d68e8b91cf24`
- **Verification:** **CLEAN PASS** — `python -W error verify_robust_stochastic_actions.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RobustStochasticActions.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q MDP expectation suites confirming normalized decision-list weights sum to 1 and monotonic value ordering across ambiguity budgets Gamma = 0..3
- Formalized 20 Init-only Lean 4.36.0 theorems including decision_list_two_action_weights, robust_bellman_monotone_q, and probability_product_complement (ALL_ZERO_BAD)
