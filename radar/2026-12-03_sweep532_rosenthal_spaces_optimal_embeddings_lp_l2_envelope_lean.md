# Sweep #532 — Optimal Embeddings of Finite-Dimensional Rosenthal Spaces: Constructive Lean 4 l_{2k} <= l_2 Monotonicity, Sharp l_2/l_4 Envelope & Critical Weight Threshold n^{1/4 - 1/2} (`arXiv:2612.01974`)

- **Date (UTC):** 2026-12-03T01:47:28Z
- **Original author(s):** Daniel Pellegrino & Eduardo Teixeira ([arXiv:2612.01974](https://arxiv.org/abs/2612.01974))
- **Contribution:** `contributions/2026-12-03_rosenthal-spaces-optimal-embeddings-lp-l2-envelope-lean` (#516)
- **Verification:** Python `0/0/0` (`108d024003852f6c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Dimension-Universal `ℓ_{2k} ≤ ℓ_2` & Rosenthal `X_{4,w}^n` Threshold (Lean 4 `2/2`, `0 Classical.choice`):** proves `sum a_i^k <= (sum a_i)^k` for all `k >= 1`, exact `(sum a_i)^2 <= n sum a_i^2`, and the exact `w = n^{1/4 - 1/2}` collapse boundary of `cor:sections`.
  - **665-Check `ℓ_2`/`ℓ_p` Envelope & Exponent Audit (`0/0/0`):** verifies `660` exact integer norm envelopes (`p = 4, 6, 8`) plus `5` rational `cor:sections` exponent checks.
