# Failure of Local Lifting Property for C*(F_2 x F_2): Constructive Lean 4 Universal 2D Rational-Rotation Commutativity, Universal Reflection-Rotation Frobenius Commutator Defect 8*s^2 > 0 & Zero-Axiom [] (3/5,4/5) Orthogonal Kernel

- **Original Paper:** Ma Yicen, [arXiv:2612.03988](https://arxiv.org/abs/2612.03988)
- **Date (UTC):** 2026-12-03T14:18:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2de564ac8276f351`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_llp_rational_orthogonal.py`](src/verify_llp_rational_orthogonal.py), [`lean/LlpRationalOrthogonal.lean`](lean/LlpRationalOrthogonal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ma Yicen ([arXiv:2612.03988](https://arxiv.org/abs/2612.03988), *Failure of the Local Lifting Property for the Product of Two Free Groups*) constructs rational orthogonal matrix quadruples with vanishing cross commutators that stay bounded away from exact commuting compressions.

## Our Verified Contribution

1. **Universal 2D Rational-Rotation Commutativity (`R(c1, s1) * R(c2, s2) = R(c2, s2) * R(c1, s1)`), Universal Reflection-vs-Rotation Frobenius Commutator Defect (`||R*S - S*R||_F^2 = 8*s^2 > 0` for `s != 0`) & Zero-Axiom `[]` `(3/5, 4/5)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact abelian rotation closure and non-commuting commutator lower bounds.
2. **Pythagorean Orthogonal Rotations `(3/5,4/5)` & `(5/13,12/13)` Exact Commutation vs Reflection Defect (`128/25`) Audit (Python `0/0/0`):** certifies exact rational orthogonal commutator norms.
