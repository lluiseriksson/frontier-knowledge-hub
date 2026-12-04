# Sweep #3256 — Optimistic Predicate Logic: Rethinking Multi-Objective Bayesian Optimization: Constructive Lean 4 Universal bi-objective Pareto transitivity proving if candidate `y` dominates `x` componentwise (`x1 <= y1 /\ x2 <= y2`) and `z` dominates `y` (`y1 <= z1 /\ y2 <= z2`), then `z` dominates `x` (`x1 <= z1 /\ x2 <= z2`) (`arXiv:2612.02926`)

- **Date (UTC):** 2026-12-04T04:51:31Z
- **Original author(s):** Quoc Phong Nguyen, Sunil Gupta, Bryan Kian Hsiang Low, Patrick Jaillet, Svetha Venkatesh ([arXiv:2612.02926](https://arxiv.org/abs/2612.02926))
- **Contribution:** `contributions/2026-12-03_opl-mobo-pareto-lean` (#3165)
- **Verification:** Python `0/0/0` (`a21232838f0ec3c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal bi-objective Pareto transitivity proving if candidate `y` dominates `x` componentwise (`x1 <= y1 /\ x2 <= y2`) and `z` dominates `y` (`y1 <= z1 /\ y2 <= z2`), then `z` dominates `x` (`x1 <= z1 /\ x2 <= z2`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Optimistic Predicate Logic Multi-Objective Pareto Dominance Transitivity) (`0/0/0`):** exact arithmetic audit (`a21232838f0ec3c4`).
