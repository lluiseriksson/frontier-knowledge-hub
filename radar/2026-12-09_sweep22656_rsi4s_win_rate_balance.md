# Sweep #22656 — RSI4S-Bench: Benchmarking Recursive Self-Improvement for Science (`arXiv:2612.10785`, Cycle #2424)

- **Date:** 2026-12-09
- **Paper:** *RSI4S-Bench: Benchmarking Recursive Self-Improvement for Science*, `arXiv:2612.10785` (`Recursive Self-Improvement Benchmark Tournament Metrics (cs.AI, cs.LG)`)
- **Contribution:** [#20550 — `contributions/2026-12-09_rsi4s_win_rate_balance/NOTE.md`](../contributions/2026-12-09_rsi4s_win_rate_balance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22246` | **Verifier SHA-256:** `e3c19c5c4bd0a91b8fb46e1d6b9b24f9317a9011193ad7eb43956590f6cdbbb6`
- **Verification:** **CLEAN PASS** — `python -W error verify_rsi4s_win_rate_balance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Rsi4sWinRateBalance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q pairwise tournament zero-sum balance, L3/L4 composite benchmark envelope, and recursive improvement telescoping checks
- Formalized 20 Init-only Lean 4.36.0 theorems including pairInd_antisymm_sum, levelAvg2_bounds, and iterGain_telescope (ALL_ZERO_BAD)
