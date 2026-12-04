# Sweep #3432 — AD-EnKF with Adaptive Inflation for Data-Driven State Estimation: Constructive Lean 4 Universal ensemble-inflation monotonicity proving any inflation factor `1 <= lam` prevents covariance shrinkage (`P <= lam * P`), and strictly inflates positive covariance `1 <= P` whenever `2 <= lam` (`arXiv:2612.01935`)

- **Date (UTC):** 2026-12-04T07:16:59Z
- **Original author(s):** Jordan Ramassamy, Sixin Zhang, Selime Gürol, Serge Gratton ([arXiv:2612.01935](https://arxiv.org/abs/2612.01935))
- **Contribution:** `contributions/2026-12-03_adenkf-inflat-lean` (#3331)
- **Verification:** Python `0/0/0` (`28707ace17886a1e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal ensemble-inflation monotonicity proving any inflation factor `1 <= lam` prevents covariance shrinkage (`P <= lam * P`), and strictly inflates positive covariance `1 <= P` whenever `2 <= lam` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (AD-EnKF Adaptive Covariance-Inflation Anti-Collapse Lower Bound) (`0/0/0`):** exact arithmetic audit (`28707ace17886a1e`).
