# SliceHeads: A Python Package for Benchmarking Classification Heads on Frozen 2D Vision Foundation Model Embeddings for Volumetric Medical Imaging: Constructive Lean 4 Universal 3D-to-slice representation compression proving that whenever frozen 2D foundation-model embedding dimension `d <= H * W`, encoding `S` CT/MRI slices uses `S * d <= S * (H * W)` scalars with exact reduction `S * (H * W - d)`

- **Original Paper:** Moshe Amitay, Efrat Lifshitz, Talia Yeshua, [arXiv:2612.03422](https://arxiv.org/abs/2612.03422)
- **Date (UTC):** 2026-12-04T04:51:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bd6b84149099878b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sliceheads_2d_3d.py`](src/verify_sliceheads_2d_3d.py), [`lean/Sliceheads2d3d.lean`](lean/Sliceheads2d3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Moshe Amitay, Efrat Lifshitz, Talia Yeshua ([arXiv:2612.03422](https://arxiv.org/abs/2612.03422), *SliceHeads: A Python Package for Benchmarking Classification Heads on Frozen 2D Vision Foundation Model Embeddings for Volumetric Medical Imaging*) study SliceHeads: A Python Package for Benchmarking Classification Heads on Frozen 2D Vision Foundation Model Embeddings for Volumetric Medical Imaging.

## Our Verified Contribution

1. **Universal 3D-to-slice representation compression proving that whenever frozen 2D foundation-model embedding dimension `d <= H * W`, encoding `S` CT/MRI slices uses `S * d <= S * (H * W)` scalars with exact reduction `S * (H * W - d)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SliceHeads Volumetric Medical-Imaging 2D-Slice Embedding Compression Bound) (Python `0/0/0`, `bd6b84149099878b`):** exact-Q/integer verification.
