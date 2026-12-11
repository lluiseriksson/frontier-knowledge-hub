# Sweep #30928 — End-to-End Minimax Limits for Calibrated Cold-Start Prediction from Sparse Low-Rank Histories (`arXiv:2612.17167`, Cycle #3577)

- **Date:** 2026-12-11
- **Paper:** *End-to-End Minimax Limits for Calibrated Cold-Start Prediction from Sparse Low-Rank Histories*, `arXiv:2612.17167` (`Statistics Theory (math.ST); Machine Learning (stat.ML)`)
- **Contribution:** [#27692 — `contributions/2026-12-11_minimax_cold_start_prediction/NOTE.md`](../contributions/2026-12-11_minimax_cold_start_prediction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30388` | **Verifier SHA-256:** `e9e8bbba21ce41cfc94487a43e86c937ca8b9027a6095dde645499e734217a0b`
- **Verification:** **CLEAN PASS** — `python -W error verify_minimax_cold_start_prediction.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MinimaxColdStartPrediction.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q statistical-learning suites confirming interior minimax rate min(1, 1/Psi + 1/Gamma) = 11/50 < 1, rank-1 formula, and O(N^{-3}) floor dominance
- Formalized 20 Init-only Lean 4.36.0 theorems including minimax_parallel_rate_sum, state_identifiability_denom_pos, and floor_decay_cube_monotone (ALL_ZERO_BAD)
