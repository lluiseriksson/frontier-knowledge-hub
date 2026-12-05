# Sweep #7522 — Analytical approximations as close as desired to special functions: Constructive Lean 4 Universal Approximation-Order Tightening proving higher-order analytical approximant error `1 <= eHi` strictly below lower-order truncation error `eLo` (`eHi < eLo`) shrinks residual by `eLo - eHi` with `1 ≤ eLo - eHi`, `eLo - eHi < eLo`, and `(eLo - eHi) + eHi = eLo`. (`arXiv:2406.11947`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Aviv Orly ([arXiv:2406.11947](https://arxiv.org/abs/2406.11947))
- **Contribution:** `contributions/2026-12-04_spec-fn-approx-lean` (#7254)
- **Verification:** Python `0/0/0` (`51369f5db4f8460c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Approximation-Order Tightening proving higher-order analytical approximant error `1 <= eHi` strictly below lower-order truncation error `eLo` (`eHi < eLo`) shrinks residual by `eLo - eHi` with `1 ≤ eLo - eHi`, `eLo - eHi < eLo`, and `(eLo - eHi) + eHi = eLo`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Special-Function Analytical-Approximation Iterative Error-Contraction Bound) (`0/0/0`):** exact arithmetic audit (`51369f5db4f8460c`).
