# VoxPivot: Interference-Aware Camera Selection for Target Speech Extraction: Constructive Lean 4 Universal view-reversal theorem proving swapping interferer powers `(iLo < iHi)` reverses optimal camera SINR order (`s2/iHi < s1/iLo` under cfg A vs `s1/iHi < s2/iLo` under cfg B) whenever `s1 * iLo < s2 * iHi` and `s2 * iLo < s1 * iHi`

- **Original Paper:** Haoyang Wu, Ziqian Wang, Shoudong Han, Taoran Fu, Chaoyue Li, Heng Li, [arXiv:2612.04187](https://arxiv.org/abs/2612.04187)
- **Date (UTC):** 2026-12-04T02:34:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7a1ee0a2d06a8554`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_voxpivot_sinr_rev.py`](src/verify_voxpivot_sinr_rev.py), [`lean/VoxpivotSinrRev.lean`](lean/VoxpivotSinrRev.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoyang Wu, Ziqian Wang, Shoudong Han, Taoran Fu, Chaoyue Li, Heng Li ([arXiv:2612.04187](https://arxiv.org/abs/2612.04187), *VoxPivot: Interference-Aware Camera Selection for Target Speech Extraction*) study VoxPivot: Interference-Aware Camera Selection for Target Speech Extraction.

## Our Verified Contribution

1. **Universal view-reversal theorem proving swapping interferer powers `(iLo < iHi)` reverses optimal camera SINR order (`s2/iHi < s1/iLo` under cfg A vs `s1/iHi < s2/iLo` under cfg B) whenever `s1 * iLo < s2 * iHi` and `s2 * iLo < s1 * iHi` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VoxPivot Interference-Aware Camera Selection SINR View-Reversal Theorem) (Python `0/0/0`, `7a1ee0a2d06a8554`):** exact-Q/integer verification.
