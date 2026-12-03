# Sweep #531 — Composition Index of Ghost Ideals: Constructive Lean 4 Categorical Two-Sided Ideal Closure, Test-Family Contravariance & Ideal-Power Nilpotency Bounds (`arXiv:2612.02429`)

- **Date (UTC):** 2026-12-03T01:47:28Z
- **Original author(s):** Yunze Lu, Sihao Ma & XiaoLin Danny Shi ([arXiv:2612.02429](https://arxiv.org/abs/2612.02429))
- **Contribution:** `contributions/2026-12-03_ghost-ideals-composition-index-monotonicity-and-nilpotency-lean` (#515)
- **Verification:** Python `0/0/0` (`66e4e07c2ff70fee`), Lean 4.36.0 `2/2` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Categorical Ghost-Ideal & Composition-Index Bounds (Lean 4 `2/2`, `0 Classical.choice`, `1` axiom-free):** proves two-sided ideal closure & test-family contravariance with `[]` axioms, plus descending power chain `I^{n+1} <= I^n`, nilpotency stability, and `CompIndex(I_{T2}) <= CompIndex(I_{T1})`.
  - **1,092-Check Flag-Category Ghost Ideal Audit (`0/0/0`):** verifies exact composition indices `ci = n` and sub-ideal indices `ceil(n/2)` for `n = 2..6`.
