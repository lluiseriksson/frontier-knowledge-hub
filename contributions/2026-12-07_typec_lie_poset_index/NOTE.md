# Cycle 1423 — Combinatorial Index Formula for Type C Lie Poset Algebras

- **arXiv ID**: `2612.06536` (`math.CO`)
- **Author**: Vincent E. Coll, Jr.
- **Title**: *A combinatorial index formula for type C Lie poset algebras of arbitrary height*

## Key Mathematical Structure
1. **Strictly Upper Triangular & Full Type C Index Formulas (`thm:main`)**: For the finite type C poset `P` (`2n` elements) associated with a type C Lie poset algebra:
   `\mathrm{ind}\,\mathfrak{g}_C^{\prec}(P) = \frac{\mathrm{ind}\,\mathfrak{g}^{\prec}(P) + s(P)}{2}`,
   `\mathrm{ind}\,\mathfrak{g}_C(P) = \mathrm{ind}\,\mathfrak{g}_C^{\prec}(P) - n + 2 B_C(P)`,
   where `s(P)` counts reflection-fixed strictly upper entries and `B_C(P)` counts reflected pairs of balanced subsets.
2. **Height-Three Symplectic Contact Witness (`fig:height3`)**: On `{1, 2, 3, \bar{3}, \bar{2}, \bar{1}}` with balanced pair `\{2,3\} \leftrightarrow \{\bar3, \bar2\}` (`B_C(P) = 1`, `n = 3`, `\mathrm{ind}\,\mathfrak{g}_C^\prec(P) = 2`), the formula evaluates `2 - 3 + 2(1) = 1`, yielding a contact algebra.
3. **Quasi-Reductivity Characterization (`cor:contact-index-one`)**: Resolves the type C case of Mayers--Russoniello's conjecture (`index = 1` equivalence of contact and quasi-reductivity).

## Exact & Lean Verification Artifacts
- Exact Python verifier (exact skew/symplectic Frobenius matrix rank for `fig:height3` over `Fraction` confirming index `1`, zero float): [verify_typec_lie_poset_index.py](verify_typec_lie_poset_index.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [TypeCLiePosetIndex.lean](lean/TypeCLiePosetIndex.lean)
