# Sweep #4489 — The Twin Conjugate Gradient Method for Multiple Right-hand Sides: Constructive Lean 4 Universal Multi-RHS Iteration Dominance proving per-RHS Twin-CG cost `kTwin < kSep` across `m >= 1` right-hand sides strictly reduces aggregate matvecs `m * kTwin < m * kSep` (`arXiv:2612.00381`)

- **Date (UTC):** 2026-12-04T12:06:11Z
- **Original author(s):** Nikki Herre, Ronald B. Morgan, Ishara Saparamadu, Abby Williams ([arXiv:2612.00381](https://arxiv.org/abs/2612.00381))
- **Contribution:** `contributions/2026-12-04_twin-cg-multirhs-lean` (#4386)
- **Verification:** Python `0/0/0` (`e29c47fe78c2e0a1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Multi-RHS Iteration Dominance proving per-RHS Twin-CG cost `kTwin < kSep` across `m >= 1` right-hand sides strictly reduces aggregate matvecs `m * kTwin < m * kSep` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Twin Conjugate Gradient Multi-RHS Matvec Savings Bound) (`0/0/0`):** exact arithmetic audit (`e29c47fe78c2e0a1`).
