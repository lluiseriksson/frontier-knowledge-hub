# Sweep #752 — Deterministic vs. Randomized Query Complexity D(f) = O(R(f)^2.943): Constructive Lean 4 Decision-Tree Degree/Leaf Bounds & 2 Zero-Axiom [] Kushilevitz-f6 & Exponent-Breakthrough Kernels (`arXiv:2612.04325`)

- **Date (UTC):** 2026-12-03T07:03:07Z
- **Original author(s):** Robin Kothari ([arXiv:2612.04325](https://arxiv.org/abs/2612.04325))
- **Contribution:** `contributions/2026-12-03_det-vs-rand-query-complexity-kothari-2943-and-kushilevitz-lean` (#727)
- **Verification:** Python `0/0/0` (`2cd1d57da1b2e1b2`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Decision-Tree Degree/Leaf Bounds & 2 Zero-Axiom `[]` Kushilevitz-`f_6` / `2.943 < 3` Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** certifies `deg(f) <= D(f)` and Kothari's cubic-barrier break.
  - **Exact Boolean-Function Mobius/DP Audit (`0/0/0`):** verifies exact `(deg, s, C, D)` and Huang's Sensitivity Theorem across canonical benchmarks including `f_6`.
