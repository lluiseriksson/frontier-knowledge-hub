# Restricted Melikian Algebra M(1,1) in Characteristic 5: Zero-Axiom Lean 4 Grading & eq:parts Proofs + First-Principles 125-Dim F_5 Verification of ind(M) = 3 and Invariants I_2, I_6, I_26

- **Original Paper:** Chao Ma, [arXiv:2612.02248](https://arxiv.org/abs/2612.02248)
- **Date (UTC):** 2026-12-03T01:47:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3ec939098969a7c5`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `3` axiom-free)
- **Files:** [`src/verify_melikian_algebra_index.py`](src/verify_melikian_algebra_index.py), [`lean/MelikianAlgebraIndex.lean`](lean/MelikianAlgebraIndex.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chao Ma ([arXiv:2612.02248](https://arxiv.org/abs/2612.02248), *Reduced enveloping algebras and the index of the restricted Melikian algebra*) proves `Theorem thm:main` and `Proposition prop:index`: the 125-dimensional restricted Melikian algebra `M = M(1,1)` over characteristic `5` carries an invariant symmetric bilinear form `B` (`Lemma lem:invariant`), has index `ind(M) = 3`, and admits three independent Frobenius invariants `I_2, I_6, I_{26}` with gradients `X, X^{[5]}, X^{[25]} in cent_M(X)` (`Lemma lem:gradients`).

## Our Verified Contribution

1. **Dual Grading Additivity, Zero-Axiom `eq:parts`, Dimension Cert & Invariant-Form Cyclic Symmetry (Lean 4):** Proves exact additivity of BOTH the natural grading and the auxiliary grading (`eq:shifts = (-2,-1,-5,1,-3)`) across ALL bracket rules in `eq:brackets`, proves `eq:parts` (`Res(D(h) + div(D) h) === 0 mod 5`) for ALL monomials with **ZERO axioms (`[]`)**, certifies `dim M = 125, dim P = 120, dim S = 5, dim M(0) = 4`, char-5 invariance coefficients, and Frobenius degrees `1 + 5^k = 2, 6, 26` with **ZERO axioms (`[]`)**, and proves abstract invariant-form cyclic shift `B([x,y], z) = B(x, [y,z])` with **ZERO axioms (`[]`)**!
2. **First-Principles 125-Dimensional `F_5` Construction & Exact `ind(M) = 3` Computation (Python `0/0/0`):** Builds the complete 125-dim Lie algebra `M(1,1)` over `F_5` from `eq:brackets`, verifying `rank(B) = 125`, `6,750` exact invariance checks (`Lemma lem:invariant`), `3,145` Jacobi checks, exact `F_5` RREF confirming **`dim cent_M(X) = 3` (`ind M = 3`)**, AND exact 5-map recovery of `X^{[5]}` and `X^{[25]}` confirming `rank([X, X^{[5]}, X^{[25]}]) = 3` spans `cent_M(X)`!
