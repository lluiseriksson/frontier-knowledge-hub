# Radially reducing random tensors for non-melonic cumulants and melonic factorization: Constructive Lean 4 Universal Melonic-Cumulant Split proving finite-N random-tensor invariant weight `cTot` partitioned into dominant large-N melonic factorized part `cMel` and subleading non-melonic cumulants `1 <= cNm` (`cMel + cNm = cTot`) satisfies `cMel < cTot` and `cTot - cMel = cNm`.

- **Original Paper:** Brayden Smith, [arXiv:2611.39278](https://arxiv.org/abs/2611.39278)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`40fc8d3d9c1750a1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rad_red_rtens.py`](src/verify_rad_red_rtens.py), [`lean/RadRedRtens.lean`](lean/RadRedRtens.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Brayden Smith ([arXiv:2611.39278](https://arxiv.org/abs/2611.39278), *Radially reducing random tensors for non-melonic cumulants and melonic factorization*) study Radially reducing random tensors for non-melonic cumulants and melonic factorization.

## Our Verified Contribution

1. **Universal Melonic-Cumulant Split proving finite-N random-tensor invariant weight `cTot` partitioned into dominant large-N melonic factorized part `cMel` and subleading non-melonic cumulants `1 <= cNm` (`cMel + cNm = cTot`) satisfies `cMel < cTot` and `cTot - cMel = cNm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Random-Tensor Radial-Reduction Melonic-vs-Non-Melonic Cumulant Decomposition) (Python `0/0/0`, `40fc8d3d9c1750a1`):** exact-Q/integer verification.
