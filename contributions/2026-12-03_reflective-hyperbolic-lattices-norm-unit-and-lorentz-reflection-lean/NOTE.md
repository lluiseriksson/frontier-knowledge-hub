# Reflective Hyperbolic Lattices of Rank 3 Over Z[phi] & Z[(1+sqrt(13))/2]: Zero-Axiom [] Lean 4 Norm -1 Fundamental Units, Sign-Flip Law & Universal Lorentzian Reflection Isometry

- **Original Paper:** John Mcleod, [arXiv:2612.03632](https://arxiv.org/abs/2612.03632)
- **Date (UTC):** 2026-12-03T05:43:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`082ad78d776ed377`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_reflective_hyperbolic_lattices.py`](src/verify_reflective_hyperbolic_lattices.py), [`lean/ReflectiveHyperbolicLattices.lean`](lean/ReflectiveHyperbolicLattices.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

John Mcleod ([arXiv:2612.03632](https://arxiv.org/abs/2612.03632), *Reflective Hyperbolic Lattices of Rank 3 Over `Z[phi]` and `Z[(1+sqrt(13))/2]`*) adapts Mark's classification method for strongly squarefree reflective hyperbolic lattices of rank 3 to norm-Euclidean real quadratic orders with a norm `-1` unit (`Q(sqrt(2))`, `Q(sqrt(5))`, `Q(sqrt(13))`), finding 2 new classes over `Z[sqrt(2)]`, exactly `144` classes over `Z[phi]`, and exactly `39` classes over `Z[(1+sqrt(13))/2]`.

## Our Verified Contribution

1. **Zero-Axiom `[]` Norm `-1` Fundamental Units, Universal Unit Sign-Flip & Rank-3 Lorentzian Reflection Involution/Isometry (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** exact norm `-1` certification for the fundamental units `1 + sqrt(2)` in `Z[sqrt(2)]`, `phi` in `Z[phi]`, and `1 + theta` in `Z[(1+sqrt(13))/2]`; (b) universal algebraic norm-sign flip `N(eps * x) = -N(x)` for ALL `x = a + b*theta` across all three quadratic orders; and (c) universal involution `R_r(R_r(v)) = v` and Lorentzian isometry `B(R_r(v), R_r(v)) = B(v, v)` for ANY norm-1 root `r` in rank-3 signature `(-, +, +)`.
2. **375-Pair Algebraic Ring-Norm & 12-Root Rank-3 Lorentzian Matrix Audit (Python `0/0/0`):** Verifies `N(x*y) = N(x)*N(y)` on 375 pairs and `N(eps^k) = (-1)^k` (`k = 0..12`) across all three quadratic orders, plus exact `R^2 = I, det(R) = -1, R^T G R = G` on 12 hyperbolic reflections over `Z[sqrt(2)], Z[phi], Z[(1+sqrt(13))/2]`.
