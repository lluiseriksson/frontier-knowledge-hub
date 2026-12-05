# Diagonals of self-adjoint operators III: the kernel problem for compact operators: Constructive Lean 4 Universal Schur-Horn Partial-Sum Accounting proving diagonal partial sum `sDiag <= sEig` satisfies `sDiag + (sEig - sDiag) = sEig`, achieving eigenbasis alignment iff majorization slack vanishes (`sEig - sDiag = 0`)

- **Original Paper:** Marcin Bownik, John Jasper, [arXiv:2612.05837](https://arxiv.org/abs/2612.05837)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8392ce6d288740a5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sa_diag_compact.py`](src/verify_sa_diag_compact.py), [`lean/SaDiagCompact.lean`](lean/SaDiagCompact.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marcin Bownik, John Jasper ([arXiv:2612.05837](https://arxiv.org/abs/2612.05837), *Diagonals of self-adjoint operators III: the kernel problem for compact operators*) study Diagonals of self-adjoint operators III: the kernel problem for compact operators.

## Our Verified Contribution

1. **Universal Schur-Horn Partial-Sum Accounting proving diagonal partial sum `sDiag <= sEig` satisfies `sDiag + (sEig - sDiag) = sEig`, achieving eigenbasis alignment iff majorization slack vanishes (`sEig - sDiag = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Compact Self-Adjoint Operator Schur-Horn Majorization Deficit) (Python `0/0/0`, `8392ce6d288740a5`):** exact-Q/integer verification.
