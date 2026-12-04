# The Collatz--Wielandt spectral theory for order-preserving homogeneous systems with nonlocal dispersal: Constructive Lean 4 Universal Collatz-Wielandt spectral pinching theorem proving that whenever lower and upper spectral bounds `lo <= lam <= hi` coincide (`lo = hi`), the principal eigenvalue is uniquely determined (`lam = lo` and `lam = hi`)

- **Original Paper:** Lei Zhang, Xiao-Qiang Zhao, [arXiv:2612.02914](https://arxiv.org/abs/2612.02914)
- **Date (UTC):** 2026-12-04T02:34:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eef08bd0b1af8fad`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_collatz_wielandt_cw.py`](src/verify_collatz_wielandt_cw.py), [`lean/CollatzWielandtCw.lean`](lean/CollatzWielandtCw.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lei Zhang, Xiao-Qiang Zhao ([arXiv:2612.02914](https://arxiv.org/abs/2612.02914), *The Collatz--Wielandt spectral theory for order-preserving homogeneous systems with nonlocal dispersal*) study The Collatz--Wielandt spectral theory for order-preserving homogeneous systems with nonlocal dispersal.

## Our Verified Contribution

1. **Universal Collatz-Wielandt spectral pinching theorem proving that whenever lower and upper spectral bounds `lo <= lam <= hi` coincide (`lo = hi`), the principal eigenvalue is uniquely determined (`lam = lo` and `lam = hi`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Collatz-Wielandt Spectral Sandwich Pinching Theorem) (Python `0/0/0`, `eef08bd0b1af8fad`):** exact-Q/integer verification.
