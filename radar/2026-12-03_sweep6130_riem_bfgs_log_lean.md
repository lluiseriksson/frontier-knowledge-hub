# Sweep #6130 — A robust Riemannian BFGS algorithm for minimizing the discrete logarithmic energy function: Constructive Lean 4 Universal Wolfe-Line-Search Descent proving every accepted Riemannian BFGS iterate `eNext < eCur` achieves strictly positive logarithmic-energy decrease `1 <= eCur - eNext` with exact balance `eNext + (eCur - eNext) = eCur` (`arXiv:2612.00778`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Yaguang Yang ([arXiv:2612.00778](https://arxiv.org/abs/2612.00778))
- **Contribution:** `contributions/2026-12-04_riem-bfgs-log-lean` (#5917)
- **Verification:** Python `0/0/0` (`67b424685276aace`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Wolfe-Line-Search Descent proving every accepted Riemannian BFGS iterate `eNext < eCur` achieves strictly positive logarithmic-energy decrease `1 <= eCur - eNext` with exact balance `eNext + (eCur - eNext) = eCur` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Riemannian-BFGS Discrete Logarithmic-Energy Descent Law) (`0/0/0`):** exact arithmetic audit (`67b424685276aace`).
