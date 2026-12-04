# Sweep #3111 — SliceHeads: A Python Package for Benchmarking Classification Heads on Frozen 2D Vision Foundation Model Embeddings for Volumetric Medical Imaging: Constructive Lean 4 Universal 3D-to-slice representation compression proving that whenever frozen 2D foundation-model embedding dimension `d <= H * W`, encoding `S` CT/MRI slices uses `S * d <= S * (H * W)` scalars with exact reduction `S * (H * W - d)` (`arXiv:2612.03422`)

- **Date (UTC):** 2026-12-04T04:51:03Z
- **Original author(s):** Moshe Amitay, Efrat Lifshitz, Talia Yeshua ([arXiv:2612.03422](https://arxiv.org/abs/2612.03422))
- **Contribution:** `contributions/2026-12-03_sliceheads-2d-3d-lean` (#3020)
- **Verification:** Python `0/0/0` (`bd6b84149099878b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 3D-to-slice representation compression proving that whenever frozen 2D foundation-model embedding dimension `d <= H * W`, encoding `S` CT/MRI slices uses `S * d <= S * (H * W)` scalars with exact reduction `S * (H * W - d)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SliceHeads Volumetric Medical-Imaging 2D-Slice Embedding Compression Bound) (`0/0/0`):** exact arithmetic audit (`bd6b84149099878b`).
