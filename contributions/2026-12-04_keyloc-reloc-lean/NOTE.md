# KeyLoc: Keypoints, Not Gaussians, as Landmarks for Visual Relocalization: Constructive Lean 4 Universal Sparse-Landmark Map Compression proving storing `nKey < nGs` keypoint landmarks at `b >= 1` bytes each strictly shrinks relocalization map size `nKey * b < nGs * b`

- **Original Paper:** Wenlei Yang, Alessio Mazzucchelli, Elisa Ricci, Gabriele Costante, Yiming Wang, Simone Felicioni, [arXiv:2612.05821](https://arxiv.org/abs/2612.05821)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`793b5cf690fa2def`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_keyloc_reloc.py`](src/verify_keyloc_reloc.py), [`lean/KeylocReloc.lean`](lean/KeylocReloc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenlei Yang, Alessio Mazzucchelli, Elisa Ricci, Gabriele Costante, Yiming Wang, Simone Felicioni ([arXiv:2612.05821](https://arxiv.org/abs/2612.05821), *KeyLoc: Keypoints, Not Gaussians, as Landmarks for Visual Relocalization*) study KeyLoc: Keypoints, Not Gaussians, as Landmarks for Visual Relocalization.

## Our Verified Contribution

1. **Universal Sparse-Landmark Map Compression proving storing `nKey < nGs` keypoint landmarks at `b >= 1` bytes each strictly shrinks relocalization map size `nKey * b < nGs * b` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (KeyLoc Sparse-Keypoint vs Dense-Gaussian Relocalization Memory Savings) (Python `0/0/0`, `793b5cf690fa2def`):** exact-Q/integer verification.
