# Sweep #649 — A Good Way to Find Good Hypotheses: Constructive Lean 4 Optimal Approximation-Factor Hierarchy (2 <= 3 - 2/n < 3), Improper Factor-2 & Proper Scheffe Factor-3 Engines (`arXiv:2612.03066`)

- **Date (UTC):** 2026-12-03T04:38:58Z
- **Original author(s):** Anders Aamand, Maryam Aliakbarpour, Justin Y. Chen, Sandeep Silwal, Ria Stevens & Liang-Yu Zou ([arXiv:2612.03066](https://arxiv.org/abs/2612.03066))
- **Contribution:** `contributions/2026-12-03_hypothesis-selection-optimal-factors-hierarchy-and-triangle-lean` (#633)
- **Verification:** Python `0/0/0` (`28d3e8597245b7fb`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Optimal Factor Hierarchy `2 <= 3 - 2/n < 3` & Factor-2 / Factor-3 Triangle Engines (Lean 4 `3/3`, `0 Classical.choice`):** proves `3 - 2/n = 2 <-> n = 2`, strict separation for `n >= 3`, and both improper factor-2 and proper factor-3 metric guarantees.
  - **315-Case Rational TV & Sharpness Witness Audit (`0/0/0`):** audits 99 hierarchy values, 216 TV triples, and an exact 4-point `3*OPT`-vs-`2*OPT` witness.
