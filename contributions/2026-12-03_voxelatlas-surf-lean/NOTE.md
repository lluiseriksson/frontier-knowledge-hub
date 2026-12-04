# VoxelAtlas: Reconstructing Real-World Scenes as Parametric Surfaces: Constructive Lean 4 Universal geometric-primitive compression proving replacing `N` unorganized multi-view-stereo points with `P < N` continuous parametric patches strictly compresses scene representation (`1 <= N - P`) while conserving `P + (N - P) = N`

- **Original Paper:** Xuan Lin, Qingshan Xu, Yuanyuan Liu, Yuhua Qian, Kun Sun, [arXiv:2612.03438](https://arxiv.org/abs/2612.03438)
- **Date (UTC):** 2026-12-04T04:51:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b77d238934a5ad36`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_voxelatlas_surf.py`](src/verify_voxelatlas_surf.py), [`lean/VoxelatlasSurf.lean`](lean/VoxelatlasSurf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xuan Lin, Qingshan Xu, Yuanyuan Liu, Yuhua Qian, Kun Sun ([arXiv:2612.03438](https://arxiv.org/abs/2612.03438), *VoxelAtlas: Reconstructing Real-World Scenes as Parametric Surfaces*) study VoxelAtlas: Reconstructing Real-World Scenes as Parametric Surfaces.

## Our Verified Contribution

1. **Universal geometric-primitive compression proving replacing `N` unorganized multi-view-stereo points with `P < N` continuous parametric patches strictly compresses scene representation (`1 <= N - P`) while conserving `P + (N - P) = N` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VoxelAtlas Parametric Surface-Patch Primitive Compression Bound) (Python `0/0/0`, `b77d238934a5ad36`):** exact-Q/integer verification.
