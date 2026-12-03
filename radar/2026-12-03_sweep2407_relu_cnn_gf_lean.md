# Sweep #2407 — Alignment and Convergence Analyses of Gradient Flow in Two-Layer Convolutional Neural Networks: Constructive Lean 4 Universal ReLU positive-part theorem (`reluInt x := if 0 ≤ x then x else 0`) (`arXiv:2612.02304`)

- **Date (UTC):** 2026-12-03T22:41:57Z
- **Original author(s):** Wang Xiang, Saptarshi Chakraborty ([arXiv:2612.02304](https://arxiv.org/abs/2612.02304))
- **Contribution:** `contributions/2026-12-03_relu-cnn-gf-lean` (#2338)
- **Verification:** Python `0/0/0` (`df90d41cbd61c719`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal ReLU positive-part theorem (`reluInt x := if 0 ≤ x then x else 0`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Two-Layer ReLU CNN Gradient Flow: Exact ReLU Signed Decomposition Law) (`0/0/0`):** exact arithmetic audit (`df90d41cbd61c719`).
