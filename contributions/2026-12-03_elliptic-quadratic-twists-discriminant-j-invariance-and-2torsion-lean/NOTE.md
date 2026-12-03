# Moments of Integral Points on Quadratic Twists of Elliptic Curves: Constructive Lean 4 Discriminant Scaling, j-Invariance, 2-Torsion Persistence & Square-Twist Iso

- **Original Paper:** Seokhyun Choi, [arXiv:2612.01601](https://arxiv.org/abs/2612.01601)
- **Date (UTC):** 2026-12-03T01:47:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`57039f0b7d425b13`), Lean 4.36.0 `3/3` (`[propext]` only, `0 Classical.choice`)
- **Files:** [`src/verify_elliptic_quadratic_twists.py`](src/verify_elliptic_quadratic_twists.py), [`lean/EllipticQuadraticTwists.lean`](lean/EllipticQuadraticTwists.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Seokhyun Choi ([arXiv:2612.01601](https://arxiv.org/abs/2612.01601), *Moments of the number of integral points on quadratic twists of elliptic curves*) studies integral-point moments on the quadratic twist family `E_D : y^2 = x^3 + D^2 A x + D^3 B` after excluding rational 2-torsion points.

## Our Verified Contribution

1. **Discriminant Scaling, Exact `j`-Invariance, Twist Composition, 2-Torsion Persistence & Square-Twist Isomorphism (Lean 4 `3/3`, `[propext]` only, `0 Classical.choice`):** Proves constructively for ALL `(A, B, D, D1, D2, k, x, y) ∈ ℤ^8`: (a) `Δ(E_D) = D^6 Δ(E)` and `c_4(E_D)^3 Δ(E) = c_4(E)^3 Δ(E_D)` (exact `j`-invariant invariance); (b) exact twist composition `(E_{D1})_{D2} = E_{D1 D2}`; (c) universal rational 2-torsion persistence `(x, 0) ∈ E[2] → (D x, 0) ∈ E_D[2]` for every `D` (algebraically explaining Choi's 2-torsion exclusion); and (d) exact square-twist integral-point transport `(x, y) ∈ E → (k^2 x, k^3 y) ∈ E_{k^2}`.
2. **1,569-Check Elliptic Quadratic-Twist Audit (Python `0/0/0`):** Audits 1,062 `Δ`/`j`-invariance checks, 192 twist-composition checks, 270 rational 2-torsion persistence checks, and 45 square-twist integral-point transports.
