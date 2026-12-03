# Sweep #678 — Positively Curved Graphs Without Even Cycles: Lean 4 Exact Kantorovich-Rubinstein Dual Curvature on K_5 . K_5 (kappa = +1/4, +5/4) & Zero-Axiom [] Sharpness of Delta <= 8 (`arXiv:2612.03256`)

- **Date (UTC):** 2026-12-03T05:43:56Z
- **Original author(s):** Linyuan Lu ([arXiv:2612.03256](https://arxiv.org/abs/2612.03256))
- **Contribution:** `contributions/2026-12-03_positively-curved-c6free-k5-wedge-k5-kantorovich-sharp-degree8-lean` (#660)
- **Verification:** Python `0/0/0` (`e5d132b9b26f8f2e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Exact Kantorovich-Rubinstein Dual Curvature on `K_5 . K_5` & Zero-Axiom `[]` `Delta = 8` Sharpness (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `kappa(v_0, u) = +1/4 > 0`, `kappa(u_1, u_2) = +5/4 > 0`, and zero-axiom `C_6`-free `Delta = 8, delta = 4`.
  - **Exact Primal-Dual LLY Curvature Audit on `K_5 . K_5` & `K_r . K_r` (`0/0/0`):** verifies all 20 edges of `K_5 . K_5` and exact `kappa_hub = 1/(r-1)` law.
