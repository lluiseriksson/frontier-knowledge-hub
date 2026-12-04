# Protecting astronomical sources during adaptive spatial filtering for radio frequency interference mitigation with the LAMBDA dipole array: Constructive Lean 4 Universal multi-subband interference-suppression dominance proving per-channel spatial nulling (`iPost < iPre`) strictly reduces cumulative RFI leakage across `1 <= S` frequency channels (`S * iPost < S * iPre`)

- **Original Paper:** J. Smallwood, A. Deller, A. Jameson, C. Phillips, J. Cook, T. Vernstrom, [arXiv:2612.00423](https://arxiv.org/abs/2612.00423)
- **Date (UTC):** 2026-12-04T07:17:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c01dd1639df79fa8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lambda_rfi_protect.py`](src/verify_lambda_rfi_protect.py), [`lean/LambdaRfiProtect.lean`](lean/LambdaRfiProtect.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

J. Smallwood, A. Deller, A. Jameson, C. Phillips, J. Cook, T. Vernstrom ([arXiv:2612.00423](https://arxiv.org/abs/2612.00423), *Protecting astronomical sources during adaptive spatial filtering for radio frequency interference mitigation with the LAMBDA dipole array*) study Protecting astronomical sources during adaptive spatial filtering for radio frequency interference mitigation with the LAMBDA dipole array.

## Our Verified Contribution

1. **Universal multi-subband interference-suppression dominance proving per-channel spatial nulling (`iPost < iPre`) strictly reduces cumulative RFI leakage across `1 <= S` frequency channels (`S * iPost < S * iPre`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LAMBDA Dipole-Array Adaptive Spatial-Filtering RFI Suppression Law) (Python `0/0/0`, `c01dd1639df79fa8`):** exact-Q/integer verification.
