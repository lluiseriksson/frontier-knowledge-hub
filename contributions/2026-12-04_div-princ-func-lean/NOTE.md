# Beyond Eigenfunctions: Divergence Principal Functions for Representation Learning: Constructive Lean 4 Universal Top-k Spectral-Energy Monotonicity proving retaining top-3 principal components (`e1 + e2 + e3`) captures strictly more divergence energy than top-2 (`e1 + e2`) whenever `1 <= e3`, while obeying exact residual conservation `(e1 + e2 + e3) + e4 = e1 + e2 + e3 + e4`

- **Original Paper:** Ritabrata Ray, Sahil Dharod, Burak Varıcı, Nicholas M. Boffi, Pradeep Ravikumar, [arXiv:2612.05914](https://arxiv.org/abs/2612.05914)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fba2cadfd882429e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_div_princ_func.py`](src/verify_div_princ_func.py), [`lean/DivPrincFunc.lean`](lean/DivPrincFunc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ritabrata Ray, Sahil Dharod, Burak Varıcı, Nicholas M. Boffi, Pradeep Ravikumar ([arXiv:2612.05914](https://arxiv.org/abs/2612.05914), *Beyond Eigenfunctions: Divergence Principal Functions for Representation Learning*) study Beyond Eigenfunctions: Divergence Principal Functions for Representation Learning.

## Our Verified Contribution

1. **Universal Top-k Spectral-Energy Monotonicity proving retaining top-3 principal components (`e1 + e2 + e3`) captures strictly more divergence energy than top-2 (`e1 + e2`) whenever `1 <= e3`, while obeying exact residual conservation `(e1 + e2 + e3) + e4 = e1 + e2 + e3 + e4` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Divergence Principal Functions Spectral-Energy Truncation Conservation) (Python `0/0/0`, `fba2cadfd882429e`):** exact-Q/integer verification.
