# Sweep #5605 — DFAs with Exponential Width: Constructive Lean 4 Universal Exponential-Width Doubling Identity proving every transition step `n >= 1` doubles active DFA state-layer width `2 ^ n = 2 * 2 ^ (n - 1)` and strictly expands width `2 ^ (n - 1) < 2 ^ n` (`arXiv:2612.05989`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Daniel Alexander Spenner ([arXiv:2612.05989](https://arxiv.org/abs/2612.05989))
- **Contribution:** `contributions/2026-12-04_dfa-exp-width-lean` (#5441)
- **Verification:** Python `0/0/0` (`4cb4158d622888cc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Exponential-Width Doubling Identity proving every transition step `n >= 1` doubles active DFA state-layer width `2 ^ n = 2 * 2 ^ (n - 1)` and strictly expands width `2 ^ (n - 1) < 2 ^ n` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Exponential-Width DFA Layer-Doubling Recurrence & Strict Growth) (`0/0/0`):** exact arithmetic audit (`4cb4158d622888cc`).
