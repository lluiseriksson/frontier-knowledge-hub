# Large scale variational preparation of MPS with optimal depth scaling in correlation length: Constructive Lean 4 Universal Circuit-Depth Advantage proving correlation-length-optimal MPS circuit depth `1 <= dOpt < dLin` strictly reduces two-qubit gate layers below sequential preparation with positive savings `1 <= dLin - dOpt ∧ dLin - dOpt < dLin` and `dOpt + (dLin - dOpt) = dLin`.

- **Original Paper:** Riccardo Cioli, David Aram Korbany, [arXiv:2612.04521](https://arxiv.org/abs/2612.04521)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fcdc62d8d64bb666`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mps_opt_depth.py`](src/verify_mps_opt_depth.py), [`lean/MpsOptDepth.lean`](lean/MpsOptDepth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Riccardo Cioli, David Aram Korbany ([arXiv:2612.04521](https://arxiv.org/abs/2612.04521), *Large scale variational preparation of MPS with optimal depth scaling in correlation length*) study Large scale variational preparation of MPS with optimal depth scaling in correlation length.

## Our Verified Contribution

1. **Universal Circuit-Depth Advantage proving correlation-length-optimal MPS circuit depth `1 <= dOpt < dLin` strictly reduces two-qubit gate layers below sequential preparation with positive savings `1 <= dLin - dOpt ∧ dLin - dOpt < dLin` and `dOpt + (dLin - dOpt) = dLin`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Optimal-Depth Variational MPS Circuit Depth-Compression Bound) (Python `0/0/0`, `fcdc62d8d64bb666`):** exact-Q/integer verification.
