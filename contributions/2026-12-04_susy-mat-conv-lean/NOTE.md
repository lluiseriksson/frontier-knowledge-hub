# Same Pieces, Different Particles: Identity and Conversion in Supersymmetric Matrix Scattering: Constructive Lean 4 Universal S-Matrix Unitarity Split proving total scattering probability `pTot` partitioned into elastic identity-preserving channel `pEl` and parton-rearrangement conversion channel `1 <= pCnv` (`pEl + pCnv = pTot`) satisfies `pEl < pTot` and `pTot - pEl = pCnv`.

- **Original Paper:** Mai Qi, [arXiv:2611.41607](https://arxiv.org/abs/2611.41607)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9f94a94c471bd03a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_susy_mat_conv.py`](src/verify_susy_mat_conv.py), [`lean/SusyMatConv.lean`](lean/SusyMatConv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mai Qi ([arXiv:2611.41607](https://arxiv.org/abs/2611.41607), *Same Pieces, Different Particles: Identity and Conversion in Supersymmetric Matrix Scattering*) study Same Pieces, Different Particles: Identity and Conversion in Supersymmetric Matrix Scattering.

## Our Verified Contribution

1. **Universal S-Matrix Unitarity Split proving total scattering probability `pTot` partitioned into elastic identity-preserving channel `pEl` and parton-rearrangement conversion channel `1 <= pCnv` (`pEl + pCnv = pTot`) satisfies `pEl < pTot` and `pTot - pEl = pCnv`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Supersymmetric Matrix-Scattering Elastic-Identity vs Species-Conversion Unitarity) (Python `0/0/0`, `9f94a94c471bd03a`):** exact-Q/integer verification.
