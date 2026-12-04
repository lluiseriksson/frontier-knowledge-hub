# MELT: Multimodal Efficient Layer Trimming without Labels: Constructive Lean 4 Universal Layer-Trimming Depth Reduction proving nonzero trimmed layers `lTrim >= 1` with `lKept + lTrim = lFull` implies `lKept < lFull`

- **Original Paper:** Alireza Parsay, Parsa Madinei, Miguel Eckstein, Ramtin Pedarsani, [arXiv:2612.00402](https://arxiv.org/abs/2612.00402)
- **Date (UTC):** 2026-12-04T12:06:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4351b74cee51733b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_melt_layer_trim.py`](src/verify_melt_layer_trim.py), [`lean/MeltLayerTrim.lean`](lean/MeltLayerTrim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alireza Parsay, Parsa Madinei, Miguel Eckstein, Ramtin Pedarsani ([arXiv:2612.00402](https://arxiv.org/abs/2612.00402), *MELT: Multimodal Efficient Layer Trimming without Labels*) study MELT: Multimodal Efficient Layer Trimming without Labels.

## Our Verified Contribution

1. **Universal Layer-Trimming Depth Reduction proving nonzero trimmed layers `lTrim >= 1` with `lKept + lTrim = lFull` implies `lKept < lFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MELT Label-Free Multimodal Layer-Trimming Depth Bound) (Python `0/0/0`, `4351b74cee51733b`):** exact-Q/integer verification.
