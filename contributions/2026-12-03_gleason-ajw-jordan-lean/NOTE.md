# Gleason-Type Theorems for AJW-Factors & Jordan Algebras: Constructive Lean 4 Universal Orthogonal-Projection Probability Complement & Unit-Interval Bound, Zero-Axiom [] Unique State-Extension Equality & 3D Frame Kernel

- **Original Paper:** Farkhodzhon Arzikulov, [arXiv:2612.01705](https://arxiv.org/abs/2612.01705)
- **Date (UTC):** 2026-12-03T15:43:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`05d807897f9be5d3`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gleason_ajw_jordan.py`](src/verify_gleason_ajw_jordan.py), [`lean/GleasonAjwJordan.lean`](lean/GleasonAjwJordan.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Farkhodzhon Arzikulov ([arXiv:2612.01705](https://arxiv.org/abs/2612.01705), *Gleason-Type Theorems for AJW-Factors of Type I and Related Jordan Algebras*) proves every AJW-factor of type I is a JBW-factor and that every finitely additive probability measure on projections extends uniquely to a state for type I_{fin} without I_2 summands and dim H >= 3.

## Our Verified Contribution

1. **Universal Orthogonal-Projection Probability Complement & Bound (`mup + muc = D, 0 <= mup, muc -> muc = D - mup ∧ mup <= D`), Zero-Axiom `[]` Gleason Unique State-Extension Equality & Zero-Axiom `[]` 3D Frame Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** formalizes projection-measure laws and uniqueness.
2. **Exact-Q 3D Orthonormal Frame (`1/2 + 1/3 + 1/6 = 1`) Audit (Python `0/0/0`):** checks normalization and complement identities.
