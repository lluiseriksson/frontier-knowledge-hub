# Sweep #19970 — ExactLLM: Exhaustively Evaluated Language-Model Games for Benchmarking Shapley Value and Interaction Estimators (`arXiv:2612.11095`, Cycle #1963)

- **Date:** 2026-12-08
- **Paper:** *ExactLLM: Exhaustively Evaluated Language-Model Games for Benchmarking Shapley Value and Interaction Estimators*, `arXiv:2612.11095` (`Machine Learning & Cooperative Game Attribution (cs.LG)`)
- **Contribution:** [#18474 — `contributions/2026-12-08_exactllm_shapley_harsanyi_games/NOTE.md`](../contributions/2026-12-08_exactllm_shapley_harsanyi_games/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20000` | **Verifier SHA-256:** `1309610ddd802d4e62324465f1c18e123fc704d9830beb692ab8a61acd094ab2`
- **Verification:** **CLEAN PASS** — `python -W error verify_exactllm_shapley_harsanyi_games.py` -> `CHECKS=87`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ExactLlmShapleyHarsanyiGames.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 87 exact-Q Mobius inversions, Harsanyi-vs-permutation Shapley identities, Grabisch SII equivalences, and relative squared error metrics
- Formalized 20 Init-only Lean 4.36.0 theorems including pairDividend_reconstruction, pairDividend_additive_zero, and two_player_efficiency_scaled (ALL_ZERO_BAD)
