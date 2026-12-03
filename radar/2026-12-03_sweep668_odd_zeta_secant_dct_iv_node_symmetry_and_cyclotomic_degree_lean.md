# Sweep #668 — Odd Zeta Values and the Secant Kernel (DCT-IV Cyclotomic Approximants): Constructive Lean 4 Node-Pairing Symmetry, Real Cyclotomic Degree 2(p - 1) & Euler Factor >= 7/8 (`arXiv:2612.03542`)

- **Date (UTC):** 2026-12-03T04:38:59Z
- **Original author(s):** Jesse D. Wei & Guo Wei ([arXiv:2612.03542](https://arxiv.org/abs/2612.03542))
- **Contribution:** `contributions/2026-12-03_odd-zeta-secant-dct-iv-node-symmetry-and-cyclotomic-degree-lean` (#652)
- **Verification:** Python `0/0/0` (`857ed38d54f6fc3a`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **DCT-IV Node Symmetry, Real Cyclotomic Degree `2(p - 1)` & Euler Factor `>= 7/8` (Lean 4 `3/3`, `0 Classical.choice`):** proves `theta_k + theta_{m+1-k} = pi/2`, `deg(Q(omega_{8p})^+) = 2(p - 1)`, and `1 - 2^{-(2n+1)} >= 7/8` for all `n >= 1`.
  - **247-Case DCT-IV, `P_{2n}'' = -P_{2n - 2}` & Block-Sign Tail Audit (`0/0/0`):** checks 24 odd primes, 210 node pairs, 7 differential recurrences, and 6 `zeta(3)/zeta(5)` tail bounds.
