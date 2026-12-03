# Mathieu-McKay-Thompson Series of Mathieu Moonshine via Zwegers' mu-Function: ALL-3 ZERO-AXIOM [] Lean 4 |M_24| = Sum d_i^2 = 244,823,040, H(tau) Decompositions & Jacobi eta^3

- **Original Paper:** Titus Pavlovic & Sander Zwegers, [arXiv:2612.04047](https://arxiv.org/abs/2612.04047)
- **Date (UTC):** 2026-12-03T07:03:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d412df766780ad79`), Lean 4.36.0 `3/3` (**ALL `3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mathieu_moonshine_m24.py`](src/verify_mathieu_moonshine_m24.py), [`lean/MathieuMoonshineM24.lean`](lean/MathieuMoonshineM24.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Titus Pavlovic and Sander Zwegers ([arXiv:2612.04047](https://arxiv.org/abs/2612.04047), *A Construction of the Mathieu-McKay-Thompson Series of Mathieu Moonshine using Zwegers' `mu`-Function*) express the weight-`1/2` mock modular Mathieu-McKay-Thompson series attached to conjugacy classes of `M_{24}` via Zwegers' Appell-Lerch `mu`-function and the Weierstrass `wp`-function.

## Our Verified Contribution

1. **ALL-3 ZERO-AXIOM `[]` `M_{24}` Group-Order Burnside Identity `sum_{i=1}^{26} d_i^2 = 244,823,040`, Exact `H(tau)` `M_{24}`-Irrep Decompositions & Jacobi `eta^3` Shadow Identity (Lean 4 `3/3`, ALL `3` axiom-free `[]`, `0 Classical.choice`):** Proves with ZERO axioms (`[]` on every theorem!): (a) exact Frobenius-Burnside sum of squares of ALL 26 irreducible representation degrees of `M_{24}` equals `|M_{24}| = 244,823,040 = 2^10 * 3^3 * 5 * 7 * 11 * 23`; (b) exact Eguchi-Ooguri-Tachikawa `M_{24}`-module decompositions for `H(tau)` coefficients `A_1 = 90 = 45 + 45'`, `A_2 = 462 = 231 + 231'`, `A_3 = 1540 = 770 + 770'`, `A_4 = 4554 = 2277 + 2277'`, `A_5 = 11592 = 5796 + 5796'`, and `A_6 = 27830 = 2*3520 + 2*10395`; and (c) exact Jacobi `eta^3` theta-shadow `q`-series coefficients `(-1)^k (2k+1)` matching `prod (1 - q^n)^3` up to `q^{36}`.
2. **Exact `M_{24}` Character-Degree, `H(tau)` `48`-Divisibility & Jacobi `eta^3` / Appell-Lerch `q`-Series Audit (Python `0/0/0`):** Verifies all 26 `M_{24}` irrep degrees, `H(tau)` coefficients `n = 1..10` and `M_{24}` decompositions, `24 * eta^3` shadow match to `q^{40}`, and `2A`/`3A`/`4B` McKay-Thompson congruences.
