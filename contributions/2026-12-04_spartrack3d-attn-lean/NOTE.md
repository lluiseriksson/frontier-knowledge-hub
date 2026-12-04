# SparTrack3D: Spatial Attention Distributions for Robust Tracking in 3D: Constructive Lean 4 Universal sparse 3D-tracking speedup proving attending to `k < N` spatial support points for each of `1 <= Q` tracked 3D query tracks strictly beats dense all-point attention (`Q * k < Q * N`)

- **Original Paper:** Mingqi Jiang, Aravindhan K Krishnan, Nilesh Suriyarachchi, Omid Alizadeh, Li Fuxin, Luca Carlone, [arXiv:2612.01257](https://arxiv.org/abs/2612.01257)
- **Date (UTC):** 2026-12-04T09:45:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ceeac94bebf045d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spartrack3d_attn.py`](src/verify_spartrack3d_attn.py), [`lean/Spartrack3dAttn.lean`](lean/Spartrack3dAttn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingqi Jiang, Aravindhan K Krishnan, Nilesh Suriyarachchi, Omid Alizadeh, Li Fuxin, Luca Carlone ([arXiv:2612.01257](https://arxiv.org/abs/2612.01257), *SparTrack3D: Spatial Attention Distributions for Robust Tracking in 3D*) study SparTrack3D: Spatial Attention Distributions for Robust Tracking in 3D.

## Our Verified Contribution

1. **Universal sparse 3D-tracking speedup proving attending to `k < N` spatial support points for each of `1 <= Q` tracked 3D query tracks strictly beats dense all-point attention (`Q * k < Q * N`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SparTrack3D Sparse Spatial-Attention 3D Tracking Dominance) (Python `0/0/0`, `ceeac94bebf045d2`):** exact-Q/integer verification.
