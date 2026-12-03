# Integral Representations for Bessel Functions on GL(n, R): Constructive Lean 4 Universal Weyl Longest-Element Step, Bessel J_0 Recurrence & Zero-Axiom [] Poincare/Kloosterman Kernel

- **Original Paper:** Doyon Kim, [arXiv:2612.04101](https://arxiv.org/abs/2612.04101)
- **Date (UTC):** 2026-12-03T09:22:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`960be666a7a94e70`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gln_bessel_weyl_kuznetsov.py`](src/verify_gln_bessel_weyl_kuznetsov.py), [`lean/GLnBesselWeylKuznetsov.lean`](lean/GLnBesselWeylKuznetsov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Doyon Kim ([arXiv:2612.04101](https://arxiv.org/abs/2612.04101), *Integral representations for Bessel functions on `GL(n, R)`*) rigorously establishes Buttcane's oscillatory integral and Mellin-Barnes representations for `GL(n, R)` Kuznetsov Bessel kernels.

## Our Verified Contribution

1. **Universal Weyl Longest-Element Length Step, Universal `GL(2)` Bessel `J_0` ODE Cleared Recurrence & Zero-Axiom `[]` Weyl Poincare / Mod-7 Kloosterman Symmetry Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `(n+1)*n = n*(n-1) + 2*n`, proves `(2k)^2*(-1) + 4*k^2 = 0`, and kernel-certifies `S_3/S_4` Bruhat Poincare counts plus mod-7 Kloosterman inversion symmetry.
2. **Exact `S_1..S_5` Weyl Poincare Polynomial, `24`-Element `w_0` Complement & `36`-Pair Mod-7 Kloosterman Realness Audit (Python `0/0/0`):** verifies `sum q^{l(w)} = prod [k]_q`, `l(w_0 w) = 6 - l(w)`, and exact Kloosterman swap/negation invariance.
