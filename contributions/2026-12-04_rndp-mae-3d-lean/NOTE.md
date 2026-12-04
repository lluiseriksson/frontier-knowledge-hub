# RNDP-MAE: Multi-scale Contrastive 3D Representation Learning from Point Clouds and RGB-D Images with Masked Autoencoders: Constructive Lean 4 Universal High-Masking MAE Efficiency Bound proving that masking at least 50% of 3D point/RGB-D patches (`nVis <= nMask`, `nVis + nMask = nTot`) guarantees `2 * nVis <= nTot` and at least 4x encoder self-attention reduction `4 * (nVis * nVis) <= nTot * nTot`

- **Original Paper:** Shihab Aaqil Ahamed, Akthas Absar, Shanaka Liyanaarachchi, Chathurya Wijethunga, Mohamed Afham, Muhammad Haris Khan, Ranga Rodrigo, [arXiv:2612.05486](https://arxiv.org/abs/2612.05486)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3a929f1b02488192`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rndp_mae_3d.py`](src/verify_rndp_mae_3d.py), [`lean/RndpMae3d.lean`](lean/RndpMae3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shihab Aaqil Ahamed, Akthas Absar, Shanaka Liyanaarachchi, Chathurya Wijethunga, Mohamed Afham, Muhammad Haris Khan, Ranga Rodrigo ([arXiv:2612.05486](https://arxiv.org/abs/2612.05486), *RNDP-MAE: Multi-scale Contrastive 3D Representation Learning from Point Clouds and RGB-D Images with Masked Autoencoders*) study RNDP-MAE: Multi-scale Contrastive 3D Representation Learning from Point Clouds and RGB-D Images with Masked Autoencoders.

## Our Verified Contribution

1. **Universal High-Masking MAE Efficiency Bound proving that masking at least 50% of 3D point/RGB-D patches (`nVis <= nMask`, `nVis + nMask = nTot`) guarantees `2 * nVis <= nTot` and at least 4x encoder self-attention reduction `4 * (nVis * nVis) <= nTot * nTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RNDP-MAE High-Masking 3D Autoencoder Encoder-Token Reduction Bound) (Python `0/0/0`, `3a929f1b02488192`):** exact-Q/integer verification.
