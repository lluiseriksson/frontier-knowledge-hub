# Sweep #585 — Parreau-Widom Constant & Polynomial Critical Escape: Constructive Lean 4 Iterated Critical-Point Recursion, Chebyshev -1 mod d^k Progression & Sharp Dyadic Gap Sum Bound (`arXiv:2612.01919`)

- **Date (UTC):** 2026-12-03T02:44:33Z
- **Original author(s):** Turgay Bayraktar ([arXiv:2612.01919](https://arxiv.org/abs/2612.01919))
- **Contribution:** `contributions/2026-12-03_parreau-widom-polynomial-critical-orbit-and-dyadic-gap-bound-lean` (#569)
- **Verification:** Python `0/0/0` (`3adf439a2994b7ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Iterated Critical-Point Recursion & Sharp Dyadic Gap Bound (Lean 4 `2/2`, `0 Classical.choice`):** proves `d^(n+1)-1 = d(d^n-1)+(d-1)`, Chebyshev `-1 mod d^k`, and `∑ 2^{-N_k} <= 2 - 2^{-M} < 2` for all strictly increasing `N_k`.
  - **332-Check Parreau–Widom & Dyadic-Gap Audit (`0/0/0`):** verifies 72 degree/Chebyshev checks and 260 dyadic gap sums.
