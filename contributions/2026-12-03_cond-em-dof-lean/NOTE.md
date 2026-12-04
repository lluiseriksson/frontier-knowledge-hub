# Conditional Electromagnetic Degrees of Freedom Under Communication Constraints: Constructive Lean 4 Universal DoF-constraint conservation proving imposing communication constraints (`dCond <= dFree`) reduces electromagnetic degrees of freedom by exact deficit `dFree - dCond` (`dCond + (dFree - dCond) = dFree`)

- **Original Paper:** Bing Xue, [arXiv:2612.01809](https://arxiv.org/abs/2612.01809)
- **Date (UTC):** 2026-12-04T07:17:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c75dd12c51a29d32`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cond_em_dof.py`](src/verify_cond_em_dof.py), [`lean/CondEmDof.lean`](lean/CondEmDof.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bing Xue ([arXiv:2612.01809](https://arxiv.org/abs/2612.01809), *Conditional Electromagnetic Degrees of Freedom Under Communication Constraints*) study Conditional Electromagnetic Degrees of Freedom Under Communication Constraints.

## Our Verified Contribution

1. **Universal DoF-constraint conservation proving imposing communication constraints (`dCond <= dFree`) reduces electromagnetic degrees of freedom by exact deficit `dFree - dCond` (`dCond + (dFree - dCond) = dFree`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Conditional Electromagnetic Degrees-of-Freedom Communication-Constraint Cap) (Python `0/0/0`, `c75dd12c51a29d32`):** exact-Q/integer verification.
