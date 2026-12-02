# Sweep #387 — Limit Shape of Uniform Alternating Sign Matrices: Exact Enumeration (A_1..A_6), Arctic Circle Algebraic Identity & Reflection-Symmetry Midlines in Lean 4 (`arXiv:2612.02173`)

- **Date (UTC):** 2026-12-02T18:38:19Z
- **Original author(s):** Alexey Bufetov & Evgeny Obukhov ([arXiv:2612.02173](https://arxiv.org/abs/2612.02173))
- **Contribution:** `contributions/2026-12-02_asm-limit-shape-arctic-circle-midlines-and-enumeration-lean` (#369)
- **Verification:** Python `0/0/0` (`f4bbc523bed2b3e6`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact ASM Enumeration & Height-Function Audit (`A_1..A_6`):** exhaustively enumerates all ASMs for `N = 1..4` (`1, 2, 7, 42`), audits exact 1-Lipschitz height-function bounds and reflection symmetries (eqs. 1.4–1.5), and certifies the Zeilberger–Kuperberg formula through `N = 6` (`A_5 = 429, A_6 = 7436`) with zero axioms in Lean 4.
  - **Constructive Lean 4 Proofs of Arctic Circle & Midline Uniqueness (`4/4`, `0 Classical.choice`):** proves the arctic circle quadratic identity, boundary-midpoint tangency + strict interior liquid center, and that reflection symmetries uniquely force `2c(x,1/2)=x`, `2c(1/2,y)=y`, `4c(1/2,1/2)=1`.
