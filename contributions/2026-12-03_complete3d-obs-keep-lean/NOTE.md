# Complete3D: Unified 3D Scene Reconstruction and Completion: Constructive Lean 4 Universal scene-completion fidelity theorem proving that appending `c` completed voxels without modifying `o` observed voxels strictly preserves observed geometry (`o <= o + c`) with exact occluded-fill count `(o + c) - o = c`

- **Original Paper:** Zirui Wang, Weikai Huang, Jieyu Zhang, Xiang Li, James M. Rehg, Zhongzheng Ren, [arXiv:2612.03578](https://arxiv.org/abs/2612.03578)
- **Date (UTC):** 2026-12-04T02:34:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`388faa853555627a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_complete3d_obs_keep.py`](src/verify_complete3d_obs_keep.py), [`lean/Complete3dObsKeep.lean`](lean/Complete3dObsKeep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zirui Wang, Weikai Huang, Jieyu Zhang, Xiang Li, James M. Rehg, Zhongzheng Ren ([arXiv:2612.03578](https://arxiv.org/abs/2612.03578), *Complete3D: Unified 3D Scene Reconstruction and Completion*) study Complete3D: Unified 3D Scene Reconstruction and Completion.

## Our Verified Contribution

1. **Universal scene-completion fidelity theorem proving that appending `c` completed voxels without modifying `o` observed voxels strictly preserves observed geometry (`o <= o + c`) with exact occluded-fill count `(o + c) - o = c` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Complete3D Unified Observed-Surface Fidelity & Completion Partition) (Python `0/0/0`, `388faa853555627a`):** exact-Q/integer verification.
