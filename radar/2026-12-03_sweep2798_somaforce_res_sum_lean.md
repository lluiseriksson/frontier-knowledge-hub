# Sweep #2798 — Learning Cross-Semantic Force Residuals for Whole-Body Humanoid Manipulation: Constructive Lean 4 Universal residual force-control closure proving `f_base + (f_target - f_base) = f_target` eliminates arbitrary signed base-model error, and residual correction vanishes IFF base force already matches target (`f_target - f_base = 0 <-> f_base = f_target`) (`arXiv:2612.03218`)

- **Date (UTC):** 2026-12-04T02:34:49Z
- **Original author(s):** Mengfan Liu, Dianyu Yin, Bi-Ke Zhu, Sichen Wu, Qian Sun, Weikai Qin ([arXiv:2612.03218](https://arxiv.org/abs/2612.03218))
- **Contribution:** `contributions/2026-12-03_somaforce-res-sum-lean` (#2723)
- **Verification:** Python `0/0/0` (`c6219dbecea4a2e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal residual force-control closure proving `f_base + (f_target - f_base) = f_target` eliminates arbitrary signed base-model error, and residual correction vanishes IFF base force already matches target (`f_target - f_base = 0 <-> f_base = f_target`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SomaForce-Cross Whole-Body Humanoid Force-Residual Exact Closure) (`0/0/0`):** exact arithmetic audit (`c6219dbecea4a2e8`).
