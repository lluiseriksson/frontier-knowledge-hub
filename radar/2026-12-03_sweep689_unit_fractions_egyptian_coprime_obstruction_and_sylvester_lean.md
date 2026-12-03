# Sweep #689 — Improved Bounds for Unit Fractions Summing to 1: Constructive Lean 4 Prime/Coprime Egyptian-Free Obstruction, Sylvester Splitting & Zero-Axiom [] Canonical Identities (`arXiv:2612.04037`)

- **Date (UTC):** 2026-12-03T05:43:58Z
- **Original author(s):** Huixi Li & Zihan Zhang ([arXiv:2612.04037](https://arxiv.org/abs/2612.04037))
- **Contribution:** `contributions/2026-12-03_unit-fractions-egyptian-coprime-obstruction-and-sylvester-lean` (#671)
- **Verification:** Python `0/0/0` (`39db78691ca122b8`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Prime/Coprime Egyptian-Free Obstruction & Sylvester Splitting (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `gcd(p, Q) = 1` prevents any integer unit-fraction sum, plus exact Sylvester splitting for all `n >= 2`.
  - **1,023-Subset Prime Obstruction & Odd-Only Egyptian Audit (`0/0/0`):** exhaustively verifies all nonempty subsets of primes `<= 29`, lengths `k = 3..20`, and prime harmonic thresholds `p = 5, 277`.
