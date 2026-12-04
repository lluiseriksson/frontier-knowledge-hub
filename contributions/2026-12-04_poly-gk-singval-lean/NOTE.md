# Polynomial Preconditioned Golub-Kahan Iteration for Singular Values: Constructive Lean 4 Universal Bidiagonal Matvec Conservation Identity proving `k` outer Golub-Kahan iterations with degree-`d` polynomial preconditioner require exact forward-plus-adjoint matvecs `2 * (k * d) = (2 * k) * d`

- **Original Paper:** Hayden Henson, Kingsley Michael, Ronald B. Morgan, [arXiv:2612.00318](https://arxiv.org/abs/2612.00318)
- **Date (UTC):** 2026-12-04T12:06:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`111e40c70dc9a2bc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_poly_gk_singval.py`](src/verify_poly_gk_singval.py), [`lean/PolyGkSingval.lean`](lean/PolyGkSingval.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hayden Henson, Kingsley Michael, Ronald B. Morgan ([arXiv:2612.00318](https://arxiv.org/abs/2612.00318), *Polynomial Preconditioned Golub-Kahan Iteration for Singular Values*) study Polynomial Preconditioned Golub-Kahan Iteration for Singular Values.

## Our Verified Contribution

1. **Universal Bidiagonal Matvec Conservation Identity proving `k` outer Golub-Kahan iterations with degree-`d` polynomial preconditioner require exact forward-plus-adjoint matvecs `2 * (k * d) = (2 * k) * d` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Polynomial-Preconditioned Golub-Kahan Matvec Identity) (Python `0/0/0`, `111e40c70dc9a2bc`):** exact-Q/integer verification.
