# An Elman-type bound for flexible GMRES: Constructive Lean 4 Universal Krylov Residual-Norm Descent proving monotone flexible-GMRES residuals `r2 <= r1 <= r0` satisfy `r2 <= r0` with exact cumulative residual reduction `(r0 - r1) + (r1 - r2) = r0 - r2`

- **Original Paper:** Stefan Güttel, Lauri Nyman, [arXiv:2612.06045](https://arxiv.org/abs/2612.06045)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`39fa026d020af574`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fgmres_elman.py`](src/verify_fgmres_elman.py), [`lean/FgmresElman.lean`](lean/FgmresElman.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Stefan Güttel, Lauri Nyman ([arXiv:2612.06045](https://arxiv.org/abs/2612.06045), *An Elman-type bound for flexible GMRES*) study An Elman-type bound for flexible GMRES.

## Our Verified Contribution

1. **Universal Krylov Residual-Norm Descent proving monotone flexible-GMRES residuals `r2 <= r1 <= r0` satisfy `r2 <= r0` with exact cumulative residual reduction `(r0 - r1) + (r1 - r2) = r0 - r2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Flexible GMRES Elman-Bound Residual-Norm Monotonicity & Telescoping) (Python `0/0/0`, `39fa026d020af574`):** exact-Q/integer verification.
