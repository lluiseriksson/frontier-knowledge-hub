# Newton Polytopes & Prime Modules of Quantum Affine Algebras: Constructive Lean 4 Support-Function Minkowski Additivity, Convexity & Primitive Indecomposability

- **Original Paper:** Irfan Habib, Deniz Kus, Jian-Rong Li & Tomasz Przezdziecki, [arXiv:2612.01476](https://arxiv.org/abs/2612.01476)
- **Date (UTC):** 2026-12-03T01:47:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`284665128f51fed6`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_newton_polytope_prime.py`](src/verify_newton_polytope_prime.py), [`lean/NewtonPolytopePrime.lean`](lean/NewtonPolytopePrime.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Irfan Habib, Deniz Kus, Jian-Rong Li, and Tomasz Przezdziecki ([arXiv:2612.01476](https://arxiv.org/abs/2612.01476), *Newton polytopes and prime modules of quantum affine algebras*) prove the recursive Newton-polytope facet-normal primeness conjecture for all simply-laced finite cluster types and verify primeness in `(A_2, 5)` and `(D_4, 2)`.

## Our Verified Contribution

1. **Universal Support-Function Minkowski Additivity, Convexity, Positive Homogeneity & Primitive Indecomposability (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for arbitrary nonempty finite exponent sets `P, Q : NEList α` and additive linear functionals `f`: (a) exact Minkowski homomorphism `supp f (minkSum add P Q) = supp f P + supp f Q`; (b) exact convexity `supp (f + g) P <= supp f P + supp g P` and positive homogeneity `supp (k * f) P = k * supp f P` (`k >= 0`); and (c) exact 1D primitive lattice-segment indecomposability: if `[a1, b1] + [a2, b2]` has length `1`, then `a1 = b1 ∨ a2 = b2`.
2. **3,417-Check 3D `A_2` Newton-Polytope Audit (Python `0/0/0`):** Audits 1,875 3D Minkowski support-additivity checks, 1,500 homogeneity/convexity checks, and 42 primitive-segment indecomposability checks.
