# ExactLLM: Exhaustively Evaluated Language-Model Games for Benchmarking Shapley Value and Interaction Estimators (`arXiv:2612.11095`)

- **Cycle:** `#1963` | **Contrib:** `#18474` | **Sweep:** `#19970`
- **Opportunity ID:** `OPP-2026-12-08-20000`
- **Domain:** `Machine Learning & Cooperative Game Attribution (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_exactllm_shapley_harsanyi_games.py`](./verify_exactllm_shapley_harsanyi_games.py) — `CHECKS=87`, `OVERALL: ALL PASS`, `CERT_SHA256=1309610ddd802d4e62324465f1c18e123fc704d9830beb692ab8a61acd094ab2`
- **Lean 4.36.0 Module:** [`lean/ExactLlmShapleyHarsanyiGames.lean`](./lean/ExactLlmShapleyHarsanyiGames.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes exhaustive cooperative LLM attribution games verifying exact Mobius-Harsanyi Shapley values, second-order SII equivalence, efficiency, and RSE error bounds.

- Verified 87 exact-Q Mobius inversions, Harsanyi-vs-permutation Shapley identities, Grabisch SII equivalences, and relative squared error metrics
- Formalized 20 Init-only Lean 4.36.0 theorems including pairDividend_reconstruction, pairDividend_additive_zero, and two_player_efficiency_scaled (ALL_ZERO_BAD)
