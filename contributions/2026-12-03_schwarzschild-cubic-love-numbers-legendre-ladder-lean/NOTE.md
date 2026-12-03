# Cubic Love Numbers of Schwarzschild Black Holes: Constructive Lean 4 Universal l=2,3 Static-Tide Zero-Tail ODE, SL(2,R) Casimir Step & Zero-Axiom [] l=4 / 15PN Kernel

- **Original Paper:** Julio Parra-Martinez & Alessandro Podo, [arXiv:2612.04246](https://arxiv.org/abs/2612.04246)
- **Date (UTC):** 2026-12-03T08:16:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7fc7ace9bb23dfa6`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_schwarzschild_cubic_love_numbers.py`](src/verify_schwarzschild_cubic_love_numbers.py), [`lean/SchwarzschildCubicLoveNumbers.lean`](lean/SchwarzschildCubicLoveNumbers.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Julio Parra-Martinez and Alessandro Podo ([arXiv:2612.04246](https://arxiv.org/abs/2612.04246), *Cubic Love numbers of Schwarzschild black holes: symmetry and general multipoles*) analyze the symmetry structure and vanishing/non-vanishing of static linear, quadratic, and cubic Love numbers of Schwarzschild black holes across general multipoles (including 15PN octupolar `l=3`).

## Our Verified Contribution

1. **Universal `l=2` & `l=3` Static-Tide Polynomial ODE (Exact Zero Decaying Love Tail), Universal `SL(2,R)` Casimir Step & Zero-Axiom `[]` `l=4` / `15PN` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves identically for ALL `x : Int` that `P_2` and `P_3` solve `(1-x^2)P_l'' - 2x P_l' + l(l+1)P_l = 0` with zero `r^{-l-1}` Love tail, proves `(l+1)(l+2)-l(l+1) = 2(l+1)`, and kernel-verifies `l=4` plus `5PN/7PN/15PN` orders.
2. **Exact Rational Polynomial `l=2..6` Static ODE & `SL(2,R)` Ladder-Lowering Audit (Python `0/0/0`):** verifies exact polynomial annihilation `(1-x^2)P_l' + l x P_l = l P_{l-1}` across `l=1..6`.
