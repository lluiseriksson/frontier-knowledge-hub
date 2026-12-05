# A robust Riemannian BFGS algorithm for minimizing the discrete logarithmic energy function: Constructive Lean 4 Universal Wolfe-Line-Search Descent proving every accepted Riemannian BFGS iterate `eNext < eCur` achieves strictly positive logarithmic-energy decrease `1 <= eCur - eNext` with exact balance `eNext + (eCur - eNext) = eCur`

- **Original Paper:** Yaguang Yang, [arXiv:2612.00778](https://arxiv.org/abs/2612.00778)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`67b424685276aace`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_riem_bfgs_log.py`](src/verify_riem_bfgs_log.py), [`lean/RiemBfgsLog.lean`](lean/RiemBfgsLog.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yaguang Yang ([arXiv:2612.00778](https://arxiv.org/abs/2612.00778), *A robust Riemannian BFGS algorithm for minimizing the discrete logarithmic energy function*) study A robust Riemannian BFGS algorithm for minimizing the discrete logarithmic energy function.

## Our Verified Contribution

1. **Universal Wolfe-Line-Search Descent proving every accepted Riemannian BFGS iterate `eNext < eCur` achieves strictly positive logarithmic-energy decrease `1 <= eCur - eNext` with exact balance `eNext + (eCur - eNext) = eCur` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Riemannian-BFGS Discrete Logarithmic-Energy Descent Law) (Python `0/0/0`, `67b424685276aace`):** exact-Q/integer verification.
