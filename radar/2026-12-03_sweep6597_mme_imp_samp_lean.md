# Sweep #6597 — MME-IS: Marginal mean estimation via importance sampling: Constructive Lean 4 Universal Two-Weight Kish ESS Lower Bound proving for any two positive importance weights `1 <= w1, w2`, the squared total weight `(w1 + w2)^2` strictly exceeds sum of squares `w1^2 + w2^2` (`w1 * w1 + w2 * w2 < (w1 + w2) * (w1 + w2)`, ensuring `ESS > 1`) with exact cross-term `2 * (w1 * w2)`. (`arXiv:2612.05479`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Tianyu Zhan, Yihua Gu ([arXiv:2612.05479](https://arxiv.org/abs/2612.05479))
- **Contribution:** `contributions/2026-12-04_mme-imp-samp-lean` (#6336)
- **Verification:** Python `0/0/0` (`bff04819a1de9958`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Two-Weight Kish ESS Lower Bound proving for any two positive importance weights `1 <= w1, w2`, the squared total weight `(w1 + w2)^2` strictly exceeds sum of squares `w1^2 + w2^2` (`w1 * w1 + w2 * w2 < (w1 + w2) * (w1 + w2)`, ensuring `ESS > 1`) with exact cross-term `2 * (w1 * w2)`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Importance-Sampling Kish Effective-Sample-Size Strict Positivity Bound) (`0/0/0`):** exact arithmetic audit (`bff04819a1de9958`).
