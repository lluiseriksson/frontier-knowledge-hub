# Path Lifting for the Schur-Horn Map: Constructive Lean 4 Universal 2x2 Schur-Horn Majorization, Trace Conservation & Off-Diagonal Frobenius Gap Theorem + Zero-Axiom [] Pythagorean Lift Kernel

- **Original Paper:** Tin-Yau Tam, [arXiv:2612.03004](https://arxiv.org/abs/2612.03004)
- **Date (UTC):** 2026-12-03T11:43:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee54244d1f7d3142`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_schur_horn_path_lifting.py`](src/verify_schur_horn_path_lifting.py), [`lean/SchurHornPathLifting.lean`](lean/SchurHornPathLifting.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tin-Yau Tam ([arXiv:2612.03004](https://arxiv.org/abs/2612.03004), *Path Lifting for the Schur-Horn Map*) studies path lifting properties of the Schur-Horn diagonal-projection map on Hermitian/symmetric isospectral orbits.

## Our Verified Contribution

1. **Universal 2x2 Schur-Horn Majorization, Trace Conservation & Exact Off-Diagonal Frobenius Gap `(R^2 lam1)^2 + (R^2 lam2)^2 - (d1^2 + d2^2) = 2*a12^2` + Zero-Axiom `[]` Pythagorean Lift Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively trace preservation, exact majorization sandwich `lam2 <= d1 <= lam1`, and the exact off-diagonal Frobenius deficit for every rotation `(c, s)`.
2. **3-Matrix Rational `SO(3)` Cayley Orthostochastic `P_{ij} = Q_{ij}^2` Majorization, Frobenius Gap & 2x2 Lift Audit (Python `0/0/0`):** certifies exact doubly-stochastic majorization and off-diagonal norm equality.
