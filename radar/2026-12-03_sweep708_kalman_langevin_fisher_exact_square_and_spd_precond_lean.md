# Sweep #708 — Langevin vs Kalman-Langevin Fisher-Information Decay: Constructive Lean 4 Exact Relative-Fisher Square Form, 2x2 SPD Trace-Det AM-GM & Exact Adjugate Preconditioning C*H = I (`arXiv:2612.03644`)

- **Date (UTC):** 2026-12-03T05:44:00Z
- **Original author(s):** Ibrahim Ekren & Qi Feng ([arXiv:2612.03644](https://arxiv.org/abs/2612.03644))
- **Contribution:** `contributions/2026-12-03_kalman-langevin-fisher-exact-square-and-spd-precond-lean` (#690)
- **Verification:** Python `0/0/0` (`65debcd6cfbfdd88`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Exact Relative-Fisher Square Form, 2x2 SPD AM-GM & Preconditioning Identity `C_adj * H = det(H)*I_2` (Lean 4 `3/3`, `0 Classical.choice`):** certifies exact equilibrium square form and condition-number collapse.
  - **60-Instance Rational SPD Fisher & Scale-Invariance Audit (`0/0/0`):** checks relative Fisher nonnegativity, scale invariance, and nondiagonal 2x2 SPD preconditioning.
