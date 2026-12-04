# Sweep #5297 — Mean-Reverting Neural Controlled Stochastic Differential Equations for Financial Volatility Forecasting: Constructive Lean 4 Universal Mean-Reversion Convex Sandwich proving that for mean-reversion rate `alpha <= den` and volatility above long-run mean `theta <= v`, one discrete Euler mean-reverting step `(den - alpha) * v + alpha * theta` stays monotonically trapped inside `[den * theta, den * v]` (`arXiv:2612.05357`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Sayan Dhana, Aryan Bhambub, Selvaraju Natarajana ([arXiv:2612.05357](https://arxiv.org/abs/2612.05357))
- **Contribution:** `contributions/2026-12-04_meanrev-ncde-vol-lean` (#5133)
- **Verification:** Python `0/0/0` (`de107cf9c99ff269`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Mean-Reversion Convex Sandwich proving that for mean-reversion rate `alpha <= den` and volatility above long-run mean `theta <= v`, one discrete Euler mean-reverting step `(den - alpha) * v + alpha * theta` stays monotonically trapped inside `[den * theta, den * v]` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Mean-Reverting Neural CDE Volatility Discrete Drift-Contraction Sandwich) (`0/0/0`):** exact arithmetic audit (`de107cf9c99ff269`).
