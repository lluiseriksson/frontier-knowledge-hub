# Sweep #2554 — Model-Independent Reconstruction of the Proton-Proton Source Function via Regularized Inversion: Constructive Lean 4 Universal Tikhonov spectral filter monotonicity proving `s2 / (s2 + lam) < 1` and increasing regularization `lam1 <= lam2` monotonically damps high-frequency modes (`s2*(s2+lam1) <= s2*(s2+lam2)`) (`arXiv:2612.03280`)

- **Date (UTC):** 2026-12-04T02:34:11Z
- **Original author(s):** Ao-Sheng Xiong, Qi-Wei Yuan, Duo-Lun Ge, Ming-Zhu Liu, Fu-Sheng Yu, Zhi-Wei Liu ([arXiv:2612.03280](https://arxiv.org/abs/2612.03280))
- **Contribution:** `contributions/2026-12-03_femto-tikhonov-inv-lean` (#2479)
- **Verification:** Python `0/0/0` (`fff7abed9d0aa978`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Tikhonov spectral filter monotonicity proving `s2 / (s2 + lam) < 1` and increasing regularization `lam1 <= lam2` monotonically damps high-frequency modes (`s2*(s2+lam1) <= s2*(s2+lam2)`) (Lean 4 `3/3`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Femtoscopy Source Regularized Tikhonov Filter Monotonicity) (`0/0/0`):** exact arithmetic audit (`fff7abed9d0aa978`).
