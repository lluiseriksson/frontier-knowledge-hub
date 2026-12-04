# Sweep #3136 — Coupled Activation Flow and Submodular Path Selection for Context-Bounded Knowledge Graph Question Answering: Constructive Lean 4 Universal context-budget monotonicity proving selecting fewer KG reasoning paths `k1 <= k2` of token length `L` within SLM context cap `k2 * L <= C` guarantees `k1 * L <= C` (`arXiv:2612.03321`)

- **Date (UTC):** 2026-12-04T04:51:08Z
- **Original author(s):** Yang Gao, Zuoxu Zhao, Jianshu Zhang, Xing Wang, Lin Meng ([arXiv:2612.03321](https://arxiv.org/abs/2612.03321))
- **Contribution:** `contributions/2026-12-03_kgqa-slm-submod-lean` (#3045)
- **Verification:** Python `0/0/0` (`8e88689c7cface1b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal context-budget monotonicity proving selecting fewer KG reasoning paths `k1 <= k2` of token length `L` within SLM context cap `k2 * L <= C` guarantees `k1 * L <= C` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Context-Bounded Local-SLM KGQA Submodular Path-Budget Feasibility Bound) (`0/0/0`):** exact arithmetic audit (`8e88689c7cface1b`).
