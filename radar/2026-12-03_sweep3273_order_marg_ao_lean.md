# Sweep #3273 — Order-Marginalized Scoring for Any-Order Autoregressive Models: Constructive Lean 4 Universal order-marginalization stability bound proving the two-order average log-score `(s1 + s2)/2` is sandwiched cleanly between worst-order and best-order decoding scores (`2 * min s1 s2 <= s1 + s2 <= 2 * max s1 s2` on `Int`) (`arXiv:2612.02848`)

- **Date (UTC):** 2026-12-04T04:51:34Z
- **Original author(s):** Arthur Deng, Sebastian Thrun ([arXiv:2612.02848](https://arxiv.org/abs/2612.02848))
- **Contribution:** `contributions/2026-12-03_order-marg-ao-lean` (#3182)
- **Verification:** Python `0/0/0` (`8673c3186a15f345`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal order-marginalization stability bound proving the two-order average log-score `(s1 + s2)/2` is sandwiched cleanly between worst-order and best-order decoding scores (`2 * min s1 s2 <= s1 + s2 <= 2 * max s1 s2` on `Int`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Order-Marginalized Any-Order Autoregressive Log-Score Sandwich Bound) (`0/0/0`):** exact arithmetic audit (`8673c3186a15f345`).
