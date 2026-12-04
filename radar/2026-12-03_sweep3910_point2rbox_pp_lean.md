# Sweep #3910 — Point2RBox++: Revisiting Point-Supervised Oriented Object Detection: Constructive Lean 4 Universal weak-supervision efficiency law proving labeling `1 <= N` objects by 2D center points (`2 * N`) strictly saves `3 * N` annotation parameters compared to 5-DOF rotated boxes (`2 * N < 5 * N ∧ 5 * N - 2 * N = 3 * N`) (`arXiv:2612.02039`)

- **Date (UTC):** 2026-12-04T09:44:31Z
- **Original author(s):** Xue Yang, Teng Zhang, Ziqian Fan, Mingxin Liu, Peiyuan Zhang, Fengxiang Wang ([arXiv:2612.02039](https://arxiv.org/abs/2612.02039))
- **Contribution:** `contributions/2026-12-04_point2rbox-pp-lean` (#3810)
- **Verification:** Python `0/0/0` (`00476541d4d652ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal weak-supervision efficiency law proving labeling `1 <= N` objects by 2D center points (`2 * N`) strictly saves `3 * N` annotation parameters compared to 5-DOF rotated boxes (`2 * N < 5 * N ∧ 5 * N - 2 * N = 3 * N`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Point2RBox++ Point-Supervised vs Oriented-Box Annotation-DOF Savings) (`0/0/0`):** exact arithmetic audit (`00476541d4d652ff`).
