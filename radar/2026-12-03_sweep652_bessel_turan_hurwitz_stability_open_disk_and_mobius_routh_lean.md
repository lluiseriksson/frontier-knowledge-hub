# Sweep #652 — Extended Turan Stability of Bessel Polynomials (Conjecture 4.5): Constructive Lean 4 Open-Disk |x+1|<1 Hurwitz Proof, T_1/T_2 Factorizations & Zero-Axiom [] Mobius-Routh (`arXiv:2612.03642`)

- **Date (UTC):** 2026-12-03T04:38:58Z
- **Original author(s):** Tony Newton & Jiang Zeng ([arXiv:2612.03642](https://arxiv.org/abs/2612.03642))
- **Contribution:** `contributions/2026-12-03_bessel-turan-hurwitz-stability-open-disk-and-mobius-routh-lean` (#636)
- **Verification:** Python `0/0/0` (`ea3a3764a10d1def`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Key verified results:**
  - **Open-Disk `|x + 1| < 1` Hurwitz Geometry & Zero-Axiom `[]` Mobius-Routh Certificates (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `(r + D)^2 + i^2 < D^2 -> -2D < r < 0`, exact `T_1, T_2` factorizations, and `M_1, M_2` Mobius-Routh stability.
  - **Exact Rational Routh & Mobius-Routh Audit (`n = 1..6`, deg `1..11`) (`0/0/0`):** certifies both strict Hurwitz stability and `|x + 1| < 1` containment through `T_6`.
