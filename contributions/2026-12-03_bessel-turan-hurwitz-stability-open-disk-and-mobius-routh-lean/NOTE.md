# Extended Turan Stability of Bessel Polynomials (Conjecture 4.5): Constructive Lean 4 Open-Disk |x+1|<1 Hurwitz Proof, T_1/T_2 Factorizations & Zero-Axiom [] Mobius-Routh

- **Original Paper:** Tony Newton & Jiang Zeng, [arXiv:2612.03642](https://arxiv.org/abs/2612.03642)
- **Date (UTC):** 2026-12-03T04:38:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ea3a3764a10d1def`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_bessel_turan_hurwitz.py`](src/verify_bessel_turan_hurwitz.py), [`lean/BesselTuranHurwitz.lean`](lean/BesselTuranHurwitz.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tony Newton and Jiang Zeng ([arXiv:2612.03642](https://arxiv.org/abs/2612.03642), *Extended Turan stability of Bessel polynomials via Wronskians and generalized gamma convolutions*) settle Conjecture 4.5 of Chasse, Grabarek, and Visontai (2015), proving that after removing the prescribed zero at `x = 0`, every extended Turan expression of Bessel polynomials is strictly Hurwitz stable with all nonzero zeros inside the open disk `|x + 1| < 1`.

## Our Verified Contribution

1. **Open-Disk `|x + 1| < 1` Strict-Hurwitz Geometry, Exact `T_1`/`T_2` Factorizations & Zero-Axiom `[]` Mobius-Routh Certificates (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) exact geometric inclusion: `(r + D)^2 + i^2 < D^2` (`D > 0`) forces `-2*D < r < 0` (every root in Newton-Zeng's disk `|x + 1| < 1` is strictly Hurwitz!); (b) exact algebraic Bessel Turan factorizations `y_0*y_2 - y_1^2 = x*(2x + 1)` and `y_1*y_3 - y_2^2 = x*(6x^3 + 12x^2 + 6x + 1)` with cubic Routh positivity `12*6 - 6*1 = 66 > 0`; and (c) **ZERO-AXIOM `[]`** exact Mobius-Routh certificates `M_1(w) = w + 3` and `M_2(w) = w^3 + 9w^2 + 27w + 11` (`9*27 - 1*11 = 232 > 0`, certifying `|x + 1| < 1`!).
2. **Exact Rational Routh-Hurwitz & Mobius-Routh Open-Disk Audit (`n = 1..6`, Degrees `1..11`) (Python `0/0/0`):** Verifies `10` Bessel polynomials, `6` strict Routh-Hurwitz tables, and `6` Mobius-Routh open-disk `|x + 1| < 1` tables through degree `11`.
