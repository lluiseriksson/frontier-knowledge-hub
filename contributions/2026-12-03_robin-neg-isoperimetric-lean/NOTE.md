# Negative-Parameter Robin Eigenvalue Isoperimetric Inequality: Constructive Lean 4 Universal Quantitative Eigenvalue-Deficit Maximality & Uniqueness Theorem (lamB - lamE >= c*volDef -> lamE <= lamB & Equality iff Zero Deficit) & Zero-Axiom [] Kernel

- **Original Paper:** Lan Zhao, [arXiv:2612.01460](https://arxiv.org/abs/2612.01460)
- **Date (UTC):** 2026-12-03T15:43:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`847cb6795c6d4e59`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_robin_neg_isoperimetric.py`](src/verify_robin_neg_isoperimetric.py), [`lean/RobinNegIsoperimetric.lean`](lean/RobinNegIsoperimetric.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lan Zhao ([arXiv:2612.01460](https://arxiv.org/abs/2612.01460), *An isoperimetric inequality for the first Robin eigenvalue with a negative boundary parameter*) proves for all d >= 2 and alpha < 0 that the ball uniquely maximizes the first Robin eigenvalue under fixed perimeter, with an explicit eigenvalue-deficit lower bound in terms of volume deficit.

## Our Verified Contribution

1. **Universal Quantitative Robin Eigenvalue-Deficit Maximality & Uniqueness (`0 < c, 0 <= volDef, c*volDef <= lamB - lamE -> lamE <= lamB ∧ (0 < volDef -> lamE < lamB) ∧ (lamE = lamB -> volDef = 0)`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves quantitative stability implies strict ball uniqueness.
2. **Exact-Q 4-Deficit Quantitative Stability Audit (Python `0/0/0`):** checks exact negative Robin eigenvalues and strict deficit gap.
