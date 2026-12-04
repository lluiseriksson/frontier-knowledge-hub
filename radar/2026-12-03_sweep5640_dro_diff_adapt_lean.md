# Sweep #5640 — Diffusion Adaptation Under Distribution Shifts via Distributionally Robust Optimization: Constructive Lean 4 Universal DRO Ambiguity-Radius Safety Certificate proving tightening empirical diffusion risk (`rEmp2 <= rEmp1`) at fixed shift radius `rho` lowers the certified worst-case risk ceiling `rEmp2 + rho <= rEmp1 + rho` and keeps any shifted target `rShift <= rEmp2 + rho` safely inside the original certificate (`arXiv:2612.06059`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Zifan Wang, Amir Mohammad Karimi Mamaghan, Riccardo De Santi, Ya-Ping Hsieh, Stefan Bauer, Michael M. Zavlanos, Andreas Krause, Karl H. Johansson ([arXiv:2612.06059](https://arxiv.org/abs/2612.06059))
- **Contribution:** `contributions/2026-12-04_dro-diff-adapt-lean` (#5476)
- **Verification:** Python `0/0/0` (`0fa20aeb4fb09697`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal DRO Ambiguity-Radius Safety Certificate proving tightening empirical diffusion risk (`rEmp2 <= rEmp1`) at fixed shift radius `rho` lowers the certified worst-case risk ceiling `rEmp2 + rho <= rEmp1 + rho` and keeps any shifted target `rShift <= rEmp2 + rho` safely inside the original certificate (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Distributionally Robust Diffusion Adaptation Worst-Case Risk Bound) (`0/0/0`):** exact arithmetic audit (`0fa20aeb4fb09697`).
