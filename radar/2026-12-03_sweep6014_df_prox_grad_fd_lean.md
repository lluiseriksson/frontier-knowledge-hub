# Sweep #6014 — A Derivative-Free Proximal Gradient Method with Adaptive Finite-Difference Control: Constructive Lean 4 Universal Finite-Difference Precision Margin proving refined perturbation step `hStep < hMax` strictly reduces gradient-approximation radius by `1 <= hMax - hStep` with exact sum `hStep + (hMax - hStep) = hMax` (`arXiv:2612.05823`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Matteo Lapucci, Marco Sciandrone, Elisa Trasatti ([arXiv:2612.05823](https://arxiv.org/abs/2612.05823))
- **Contribution:** `contributions/2026-12-04_df-prox-grad-fd-lean` (#5838)
- **Verification:** Python `0/0/0` (`0120c861fcfa952d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Finite-Difference Precision Margin proving refined perturbation step `hStep < hMax` strictly reduces gradient-approximation radius by `1 <= hMax - hStep` with exact sum `hStep + (hMax - hStep) = hMax` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Adaptive Finite-Difference Proximal-Gradient Step-Control Margin) (`0/0/0`):** exact arithmetic audit (`0120c861fcfa952d`).
