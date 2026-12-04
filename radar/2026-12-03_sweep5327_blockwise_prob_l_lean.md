# Sweep #5327 — A Blockwise Probability Loss Function for Multiclass Classification Learning: Constructive Lean 4 Universal Blockwise-Coarsening Simplex Conservation proving grouping four class probabilities `p1 + p2 + p3 + p4 = D` into two disjoint blocks `b1 = p1 + p2` and `b2 = p3 + p4` strictly conserves total mass `b1 + b2 = D` and satisfies `p1 <= b1 ∧ b1 <= D` (`arXiv:2612.05403`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Giovani Chrestani, Johan Thunberg, Michael Lentmaier ([arXiv:2612.05403](https://arxiv.org/abs/2612.05403))
- **Contribution:** `contributions/2026-12-04_blockwise-prob-l-lean` (#5163)
- **Verification:** Python `0/0/0` (`058eadc637001818`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Blockwise-Coarsening Simplex Conservation proving grouping four class probabilities `p1 + p2 + p3 + p4 = D` into two disjoint blocks `b1 = p1 + p2` and `b2 = p3 + p4` strictly conserves total mass `b1 + b2 = D` and satisfies `p1 <= b1 ∧ b1 <= D` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Blockwise Multiclass Probability Loss Partition-Coarsening Conservation) (`0/0/0`):** exact arithmetic audit (`058eadc637001818`).
