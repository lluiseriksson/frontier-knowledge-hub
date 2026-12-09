# RSI4S-Bench: Benchmarking Recursive Self-Improvement for Science (`arXiv:2612.10785`)

- **Cycle:** `#2424` | **Contrib:** `#20550` | **Sweep:** `#22656`
- **Opportunity ID:** `OPP-2026-12-09-22246`
- **Domain:** `Recursive Self-Improvement Benchmark Tournament Metrics (cs.AI, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_rsi4s_win_rate_balance.py`](./verify_rsi4s_win_rate_balance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e3c19c5c4bd0a91b8fb46e1d6b9b24f9317a9011193ad7eb43956590f6cdbbb6`
- **Lean 4.36.0 Module:** [`lean/Rsi4sWinRateBalance.lean`](./lean/Rsi4sWinRateBalance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies pairwise validity win-rate antisymmetry v(m,n) + v(n,m) <= 1, L3/L4 composite benchmark bounds, and step-gain telescoping.

- Verified 3 exact-Q pairwise tournament zero-sum balance, L3/L4 composite benchmark envelope, and recursive improvement telescoping checks
- Formalized 20 Init-only Lean 4.36.0 theorems including pairInd_antisymm_sum, levelAvg2_bounds, and iterGain_telescope (ALL_ZERO_BAD)
