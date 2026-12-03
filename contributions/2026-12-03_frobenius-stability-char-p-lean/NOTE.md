# Frobenius Stability & Local Cohomology in Characteristic p > 0: Constructive Lean 4 Universal Characteristic p = 2, 3 & 5 Frobenius Additivity Factorizations & Zero-Axiom [] Prime Binomial Divisibility Kernel

- **Original Paper:** Ryan E. Hunter, Emily E. Witt, [arXiv:2612.02648](https://arxiv.org/abs/2612.02648)
- **Date (UTC):** 2026-12-03T11:43:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ca04b7ec02eeb0f2`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_frobenius_stability_char_p.py`](src/verify_frobenius_stability_char_p.py), [`lean/FrobeniusStabilityCharP.lean`](lean/FrobeniusStabilityCharP.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ryan E. Hunter and Emily E. Witt ([arXiv:2612.02648](https://arxiv.org/abs/2612.02648), *Frobenius stability and the D-module structure of local cohomology*) study the Frobenius-stable subspace of top local cohomology modules over fields of positive characteristic `p > 0`.

## Our Verified Contribution

1. **Universal Characteristic `p = 2, 3, 5` Exact Frobenius Defect Factorizations `(x+y)^2 - (x^2+y^2) = 2xy`, `(x+y)^3 - (x^3+y^3) = 3xy(x+y)`, `(x+y)^5 - (x^5+y^5) = 5xy(x+y)(x^2+xy+y^2)` & Zero-Axiom `[]` Prime Binomial Divisibility Kernel (`p | C(p, k)` for `p = 2, 3, 5, 7`, failing at composite `4`) (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively Frobenius ring-homomorphism additivity across characteristics `2, 3, 5`.
2. **Prime Binomial `p = 2..11`, Exact Degree-2/3/5 Factorizations & Fermat Frobenius Fixed-Points `F_p` Audit (Python `0/0/0`):** certifies exact positive-characteristic identities.
