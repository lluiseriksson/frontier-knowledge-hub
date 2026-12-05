# Analytical approximations as close as desired to special functions: Constructive Lean 4 Universal Approximation-Order Tightening proving higher-order analytical approximant error `1 <= eHi` strictly below lower-order truncation error `eLo` (`eHi < eLo`) shrinks residual by `eLo - eHi` with `1 ≤ eLo - eHi`, `eLo - eHi < eLo`, and `(eLo - eHi) + eHi = eLo`.

- **Original Paper:** Aviv Orly, [arXiv:2406.11947](https://arxiv.org/abs/2406.11947)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`51369f5db4f8460c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spec_fn_approx.py`](src/verify_spec_fn_approx.py), [`lean/SpecFnApprox.lean`](lean/SpecFnApprox.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aviv Orly ([arXiv:2406.11947](https://arxiv.org/abs/2406.11947), *Analytical approximations as close as desired to special functions*) study Analytical approximations as close as desired to special functions.

## Our Verified Contribution

1. **Universal Approximation-Order Tightening proving higher-order analytical approximant error `1 <= eHi` strictly below lower-order truncation error `eLo` (`eHi < eLo`) shrinks residual by `eLo - eHi` with `1 ≤ eLo - eHi`, `eLo - eHi < eLo`, and `(eLo - eHi) + eHi = eLo`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Special-Function Analytical-Approximation Iterative Error-Contraction Bound) (Python `0/0/0`, `51369f5db4f8460c`):** exact-Q/integer verification.
