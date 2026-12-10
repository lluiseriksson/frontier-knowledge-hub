# When Options May Disappear: Robust Planning and Learning with Stochastic Action Sets (`arXiv:2612.09124`)

- **Cycle:** `#3067` | **Contrib:** `#24582` | **Sweep:** `#27303`
- **Opportunity ID:** `OPP-2026-12-10-27208`
- **Domain:** `Optimization and Control & Artificial Intelligence (math.OC; cs.AI; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_robust_stochastic_actions.py`](./verify_robust_stochastic_actions.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=beecf87af613aeb21be2ca5633f0c461f7c528a13f501edb9cc3d68e8b91cf24`
- **Lean 4.36.0 Module:** [`RobustStochasticActions.lean`](./RobustStochasticActions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies decision-list expectation equality eq:decision-list against full 2^3 availability enumeration eq:pda, ambiguity monotonicity V*_0 <= V*_1 <= V*_2 <= V*_3 thm:monotone, and gamma-contraction thm:wellposed.

- Verified 3 exact-Q MDP expectation suites confirming normalized decision-list weights sum to 1 and monotonic value ordering across ambiguity budgets Gamma = 0..3
- Formalized 20 Init-only Lean 4.36.0 theorems including decision_list_two_action_weights, robust_bellman_monotone_q, and probability_product_complement (ALL_ZERO_BAD)
