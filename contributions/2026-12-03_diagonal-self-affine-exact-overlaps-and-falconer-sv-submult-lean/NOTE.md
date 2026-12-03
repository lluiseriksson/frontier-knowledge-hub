# Exact Overlaps Conjecture for Diagonal Self-Affine Sets: Constructive Lean 4 Affine Semigroup Laws, Falconer Singular-Value Submultiplicativity (s=1, 3/2, 2) & Overlap Polynomial Criterion

- **Original Paper:** Ariel Rapaport, [arXiv:2612.02048](https://arxiv.org/abs/2612.02048)
- **Date (UTC):** 2026-12-03T03:40:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`38000bb4f25b3830`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_diagonal_self_affine_overlaps.py`](src/verify_diagonal_self_affine_overlaps.py), [`lean/DiagonalSelfAffineOverlaps.lean`](lean/DiagonalSelfAffineOverlaps.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ariel Rapaport ([arXiv:2612.02048](https://arxiv.org/abs/2612.02048), *The exact overlaps conjecture for diagonal self-affine sets*) proves a higher-dimensional analogue of the exact overlaps conjecture for diagonal self-affine sets and homogeneous diagonal self-affine measures, obtaining the expected dimension formula under essentially necessary assumptions.

## Our Verified Contribution

1. **Diagonal Self-Affine Semigroup, Falconer Singular-Value Submultiplicativity & Overlap Polynomial Criterion (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact semigroup associativity and evaluation homomorphism for 2D diagonal self-affine maps `T(x, y) = (a x + t, b y + u)`; (b) **exact Falconer singular-value submultiplicativity** for ALL nonnegative diagonal matrices at `s = 1` (`sigma_1(AB) <= sigma_1(A) sigma_1(B)`), `s = 2` (`det(AB) = det(A) det(B)`), and cleared `s = 3/2` (`sigma_1(AB) det(AB) <= (sigma_1(A) det(A))(sigma_1(B) det(B))`); and (c) exact homogeneous diagonal length-2 exact-overlap criterion `T_{i1} o T_{i2} = T_{j1} o T_{j2} iff (t_{i1}-t_{j1}) + a(t_{i2}-t_{j2}) = 0 ∧ (u_{i1}-u_{j1}) + b(u_{i2}-u_{j2}) = 0`.
2. **625-Check Falconer Submultiplicativity & Explicit Diagonal Overlap Audit (Python `0/0/0`):** Audits `625` diagonal contraction pairs `(a1, b1, a2, b2)` plus all `120` length-2 word pairs of a 4-map homogeneous diagonal IFS `(a=1/2, b=1/3)`.
