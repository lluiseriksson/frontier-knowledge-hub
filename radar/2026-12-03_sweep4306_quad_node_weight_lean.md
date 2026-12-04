# Sweep #4306 — An Exponentially Fitted Optimal Quadrature Formula With First Derivative in the Space $W_2^{(3,2)}(0,1)$: Constructive Lean 4 Universal quadrature-rule additivity proving evaluating a two-node integer-weighted quadrature `w1 * (f1 + g1) + w2 * (f2 + g2)` splits identically into `(w1 * f1 + w2 * f2) + (w1 * g1 + w2 * g2)` (`arXiv:2612.00947`)

- **Date (UTC):** 2026-12-04T12:05:30Z
- **Original author(s):** Abdullo R. Hayotov, Sarvarbek Z. Polvonov ([arXiv:2612.00947](https://arxiv.org/abs/2612.00947))
- **Contribution:** `contributions/2026-12-04_quad-node-weight-lean` (#4203)
- **Verification:** Python `0/0/0` (`02059ea70d44df6b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal quadrature-rule additivity proving evaluating a two-node integer-weighted quadrature `w1 * (f1 + g1) + w2 * (f2 + g2)` splits identically into `(w1 * f1 + w2 * f2) + (w1 * g1 + w2 * g2)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Exponentially-Fitted Optimal Quadrature Linear-Functional Linearity) (`0/0/0`):** exact arithmetic audit (`02059ea70d44df6b`).
