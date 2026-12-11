# End-to-End Minimax Limits for Calibrated Cold-Start Prediction from Sparse Low-Rank Histories (`arXiv:2612.17167`)

- **Cycle:** `#3577` | **Contrib:** `#27692` | **Sweep:** `#30928`
- **Opportunity ID:** `OPP-2026-12-11-30388`
- **Domain:** `Statistics Theory (math.ST); Machine Learning (stat.ML)`
- **Python Verifier (`-W error`):** [`verify_minimax_cold_start_prediction.py`](./verify_minimax_cold_start_prediction.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e9e8bbba21ce41cfc94487a43e86c937ca8b9027a6095dde645499e734217a0b`
- **Lean 4.36.0 Module:** [`MinimaxColdStartPrediction.lean`](./MinimaxColdStartPrediction.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies calibrated low-rank cold-start minimax prediction rates (thm:minimax, cor:rankone): two additive bottlenecks Psi^{-1} + Gamma^{-1} combining state identifiability Psi_Q and response estimation Gamma_Q above O(N^{-3}) floors.

- Verified 3 exact-Q statistical-learning suites confirming interior minimax rate min(1, 1/Psi + 1/Gamma) = 11/50 < 1, rank-1 formula, and O(N^{-3}) floor dominance
- Formalized 20 Init-only Lean 4.36.0 theorems including minimax_parallel_rate_sum, state_identifiability_denom_pos, and floor_decay_cube_monotone (ALL_ZERO_BAD)
