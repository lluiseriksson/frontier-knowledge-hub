# Sweep #692 — Exact POVM Steering Bound v_steer = 1 - 1/d for High-Dimensional Werner States: Constructive Lean 4 All-d >= 2 Unsteerable-Entangled Gap Monotonicity & Explicit Matrix Audit (`arXiv:2612.03902`)

- **Date (UTC):** 2026-12-03T05:43:58Z
- **Original author(s):** Yu-Xuan Zhang & Jing-Ling Chen ([arXiv:2612.03902](https://arxiv.org/abs/2612.03902))
- **Contribution:** `contributions/2026-12-03_werner-povm-steering-exact-gap-and-ppt-matrix-lean` (#674)
- **Verification:** Python `0/0/0` (`c496e0836ac8a370`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **All-`d >= 2` Strict PPT-vs-POVM Separation & Monotone Unsteerable-Entangled Gap (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `1/(d+1) < (d-1)/d`, strict monotonicity of `g(d) = (d^2-d-1)/(d(d+1))`, and zero-axiom PPT entanglement witnesses.
  - **Explicit `4x4, 9x9, 16x16` Werner Matrix & Partial-Transpose Audit (`0/0/0`):** certifies `P_-^2 = P_-`, exact PPT threshold `1/(d+1)`, and critical entanglement `-(d^2-d-1)/d^3`.
