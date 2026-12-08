# Sweep #19911 — Smith Remoteness for Exact Slow Nim with Two-Pile Moves and at Most Six Piles (`arXiv:2612.11129`, Cycle #1904)

- **Date:** 2026-12-08
- **Paper:** *Smith Remoteness for Exact Slow Nim with Two-Pile Moves and at Most Six Piles*, `arXiv:2612.11129` (`Combinatorial Game Theory (math.CO)`)
- **Contribution:** [#18415 — `contributions/2026-12-08_slow_nim_smith_remoteness/NOTE.md`](../contributions/2026-12-08_slow_nim_smith_remoteness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19941` | **Verifier SHA-256:** `a0d0a8a52d3cfdc1a6fd8c7b4585abacc537f6d953b39508c2a3bb533b375699`
- **Verification:** **CLEAN PASS** — `python -W error verify_slow_nim_smith_remoteness.py` -> `CHECKS=176`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SlowNimSmithRemoteness.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exhaustive minimax Smith remoteness R(x) on 3- and 6-pile states, exact move sum parity (-2), and all parametric exception inequalities M_4 = 2(b+c-a), M_5 = 2(a+c+d-b)
- Formalized 20 Init-only Lean 4.36.0 theorems for M_4 >= 2c, M_5 >= 2d, odd parity of GM-exception sums, and strategic B_n upper/monotonicity bounds (ALL_ZERO_BAD)
