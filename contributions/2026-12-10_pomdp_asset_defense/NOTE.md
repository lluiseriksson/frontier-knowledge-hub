# Learning to imagine the engagement: a world model for planning asset defense under partial observability (`arXiv:2612.08570`)

- **Cycle:** `#3267` | **Contrib:** `#25522` | **Sweep:** `#28393`
- **Opportunity ID:** `OPP-2026-12-10-28298`
- **Domain:** `Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_pomdp_asset_defense.py`](./verify_pomdp_asset_defense.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ce5d4b3cce5ec65ca8825497ff42adebc28e39e1e42a925a5b82c61c97357a0b`
- **Lean 4.36.0 Module:** [`PomdpAssetDefense.lean`](./PomdpAssetDefense.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact POMDP Bayes filter propagation b1 = [13/69, 56/69] with evidence normalization Z = 69/200, expected defense utility J = -18, and Bayesian attack-belief concentration 56/69 > 7/20.

- Verified 3 exact-Q POMDP defense suites confirming closed-form Markov transition + Bayes observation update, expected impact return J=-18, and posterior concentration
- Formalized 20 Init-only Lean 4.36.0 theorems including bayes_evidence_positive, belief_simplex_sum_two, and defense_cost_nonneg (ALL_ZERO_BAD)
