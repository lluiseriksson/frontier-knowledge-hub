# Smith Remoteness for Exact Slow Nim with Two-Pile Moves and at Most Six Piles (`arXiv:2612.11129`)

- **Cycle:** `#1904` | **Contrib:** `#18415` | **Sweep:** `#19911`
- **Opportunity ID:** `OPP-2026-12-08-19941`
- **Domain:** `Combinatorial Game Theory (math.CO)`
- **Python Verifier (`-W error`):** [`verify_slow_nim_smith_remoteness.py`](./verify_slow_nim_smith_remoteness.py) — `CHECKS=176`, `OVERALL: ALL PASS`, `CERT_SHA256=a0d0a8a52d3cfdc1a6fd8c7b4585abacc537f6d953b39508c2a3bb533b375699`
- **Lean 4.36.0 Module:** [`lean/SlowNimSmithRemoteness.lean`](./lean/SlowNimSmithRemoteness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Computes closed-form Smith remoteness R(x) and winning classification for Exact Slow Nim on <= 6 piles via strategic thresholds B_3..B_6 and classifies all 4-, 5-, and 6-pile GM-move exceptions.

- Verified exhaustive minimax Smith remoteness R(x) on 3- and 6-pile states, exact move sum parity (-2), and all parametric exception inequalities M_4 = 2(b+c-a), M_5 = 2(a+c+d-b)
- Formalized 20 Init-only Lean 4.36.0 theorems for M_4 >= 2c, M_5 >= 2d, odd parity of GM-exception sums, and strategic B_n upper/monotonicity bounds (ALL_ZERO_BAD)
