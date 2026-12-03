# Sweep #751 — Polynomial Congruences f_1(x_1)+...+f_n(x_n) === c mod q in Restricted Boxes: Constructive Lean 4 Exact Hensel Quadratic Lift, Universal CRT Lift & Zero-Axiom [] Mod-15 Box Kernel (`arXiv:2612.04109`)

- **Date (UTC):** 2026-12-03T07:03:07Z
- **Original author(s):** Todd Cochrane, Konstantinos Kydoniatis, Misty Ostergaard, Craig Spencer & Kathryn Wilson ([arXiv:2612.04109](https://arxiv.org/abs/2612.04109))
- **Contribution:** `contributions/2026-12-03_poly-congruence-restricted-box-hensel-crt-and-mod15-kernel-lean` (#726)
- **Verification:** Python `0/0/0` (`45e4094ebb9110d5`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Hensel Quadratic Lift, Bezout CRT Lift & Zero-Axiom `[]` `{0..3}^3 mod 15` Coverage Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact `p^a -> p^{a+1}` lifting and small-box full coverage.
  - **Restricted-Box Convolution, CRT Multiplicativity & `p^5` Hensel Audit (`0/0/0`):** verifies full box coverage mod `15, 21, 35` and multi-prime Hensel lifts.
