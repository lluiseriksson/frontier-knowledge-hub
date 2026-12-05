# Noncommutative Skin Effect from Commuting Coordinates: Constructive Lean 4 Universal Skin-Mode Partition proving total spectrum `nTot` decomposed into boundary-accumulated noncommutative skin eigenstates `nBnd` and residual bulk eigenstates `1 <= nBlk` (`nBnd + nBlk = nTot`) satisfies `nBnd < nTot` and `nTot - nBnd = nBlk`.

- **Original Paper:** Zheng Wei, Su-Peng Kou, [arXiv:2611.37330](https://arxiv.org/abs/2611.37330)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c98f12f16b297380`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_noncomm_skin_ef.py`](src/verify_noncomm_skin_ef.py), [`lean/NoncommSkinEf.lean`](lean/NoncommSkinEf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zheng Wei, Su-Peng Kou ([arXiv:2611.37330](https://arxiv.org/abs/2611.37330), *Noncommutative Skin Effect from Commuting Coordinates*) study Noncommutative Skin Effect from Commuting Coordinates.

## Our Verified Contribution

1. **Universal Skin-Mode Partition proving total spectrum `nTot` decomposed into boundary-accumulated noncommutative skin eigenstates `nBnd` and residual bulk eigenstates `1 <= nBlk` (`nBnd + nBlk = nTot`) satisfies `nBnd < nTot` and `nTot - nBnd = nBlk`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Noncommutative Skin-Effect Boundary-Localized vs Extended-Bulk Eigenstate Partition) (Python `0/0/0`, `c98f12f16b297380`):** exact-Q/integer verification.
