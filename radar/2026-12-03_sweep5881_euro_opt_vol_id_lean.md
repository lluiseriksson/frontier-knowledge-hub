# Sweep #5881 — On the identification of the variation of the volatility process from European option prices: Constructive Lean 4 Universal Butterfly-Strike Telescoping proving ordered option strikes `k1 <= k2 <= k3` satisfy `k1 <= k3` with exact wing-width decomposition `(k2 - k1) + (k3 - k2) = k3 - k1` (`arXiv:2612.04789`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Pu Ern Kow, Pu-Zhao Kow ([arXiv:2612.04789](https://arxiv.org/abs/2612.04789))
- **Contribution:** `contributions/2026-12-04_euro-opt-vol-id-lean` (#5705)
- **Verification:** Python `0/0/0` (`68b6b43b0411a190`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Butterfly-Strike Telescoping proving ordered option strikes `k1 <= k2 <= k3` satisfy `k1 <= k3` with exact wing-width decomposition `(k2 - k1) + (k3 - k2) = k3 - k1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (European-Option Volatility-Identification Strike-Spread Telescoping) (`0/0/0`):** exact arithmetic audit (`68b6b43b0411a190`).
