# Sweep #3284 — On the fundamentals of gradient-based SAT solvers: Constructive Lean 4 Universal CNF-satisfaction criterion proving under `mSat + mUnsat = M`, a candidate assignment solves the Boolean formula (`mUnsat = 0`) IFF all `M` clauses are satisfied (`mSat = M`) (`arXiv:2612.02804`)

- **Date (UTC):** 2026-12-04T04:51:37Z
- **Original author(s):** Nikolaos Karalias, Saku Peltonen, Nikita Kostin, Stefanie Jegelka ([arXiv:2612.02804](https://arxiv.org/abs/2612.02804))
- **Contribution:** `contributions/2026-12-03_grad-sat-fund-lean` (#3193)
- **Verification:** Python `0/0/0` (`bb6bbfcfe76050d4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal CNF-satisfaction criterion proving under `mSat + mUnsat = M`, a candidate assignment solves the Boolean formula (`mUnsat = 0`) IFF all `M` clauses are satisfied (`mSat = M`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Gradient-Based SAT Solver Zero-Unsatisfied-Clause Equivalence) (`0/0/0`):** exact arithmetic audit (`bb6bbfcfe76050d4`).
