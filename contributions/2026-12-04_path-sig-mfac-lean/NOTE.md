# Matrix Factorisation Techniques for Path Signatures: Constructive Lean 4 Universal Level-2 Signature Compression proving whenever factor rank obeys `2 * r < d`, storing two `d x r` factors uses strictly fewer entries `2 * r * d < d * d` than the full `d x d` level-2 path signature

- **Original Paper:** Daniil Shmelev, Cristopher Salvi, [arXiv:2612.06256](https://arxiv.org/abs/2612.06256)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`626517899e257cf2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_path_sig_mfac.py`](src/verify_path_sig_mfac.py), [`lean/PathSigMfac.lean`](lean/PathSigMfac.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniil Shmelev, Cristopher Salvi ([arXiv:2612.06256](https://arxiv.org/abs/2612.06256), *Matrix Factorisation Techniques for Path Signatures*) study Matrix Factorisation Techniques for Path Signatures.

## Our Verified Contribution

1. **Universal Level-2 Signature Compression proving whenever factor rank obeys `2 * r < d`, storing two `d x r` factors uses strictly fewer entries `2 * r * d < d * d` than the full `d x d` level-2 path signature (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Path-Signature Matrix Factorisation Level-2 Tensor Compression Bound) (Python `0/0/0`, `626517899e257cf2`):** exact-Q/integer verification.
