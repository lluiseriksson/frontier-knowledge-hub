# Sweep #1260 — LeanExplore Bench (Lean 4 Declaration Search): Constructive Lean 4 Universal Multi-Answer Reciprocal-Rank Lift Monotonicity (min(r1, r_extra) <= r1 -> MRR_multi >= MRR_single) & Zero-Axiom [] 3,200-Query Split & Engine-Ranking Kernel (`arXiv:2612.00494`)

- **Date (UTC):** 2026-12-03T15:43:24Z
- **Original author(s):** Justin Asher, Pietro Pellegrino ([arXiv:2612.00494](https://arxiv.org/abs/2612.00494))
- **Contribution:** `contributions/2026-12-03_leanexplore-bench-mrr-lean` (#1213)
- **Verification:** Python `0/0/0` (`13411334c70a72e3`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Multi-Answer MRR Lift Monotonicity & `3,200`-Query Kernel (Lean 4 `2/2`, `1` axiom-free `[]`):** proves exact non-decreasing MRR under multi-answer evaluation.
  - **Exact-Q LeanExplore Bench Audit (`0/0/0`):** checks `4 × 800 = 3200`, `5/5` engine ranks, and `55/55` rank pairs.
