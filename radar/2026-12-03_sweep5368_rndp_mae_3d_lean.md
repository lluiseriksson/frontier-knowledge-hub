# Sweep #5368 — RNDP-MAE: Multi-scale Contrastive 3D Representation Learning from Point Clouds and RGB-D Images with Masked Autoencoders: Constructive Lean 4 Universal High-Masking MAE Efficiency Bound proving that masking at least 50% of 3D point/RGB-D patches (`nVis <= nMask`, `nVis + nMask = nTot`) guarantees `2 * nVis <= nTot` and at least 4x encoder self-attention reduction `4 * (nVis * nVis) <= nTot * nTot` (`arXiv:2612.05486`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Shihab Aaqil Ahamed, Akthas Absar, Shanaka Liyanaarachchi, Chathurya Wijethunga, Mohamed Afham, Muhammad Haris Khan, Ranga Rodrigo ([arXiv:2612.05486](https://arxiv.org/abs/2612.05486))
- **Contribution:** `contributions/2026-12-04_rndp-mae-3d-lean` (#5204)
- **Verification:** Python `0/0/0` (`3a929f1b02488192`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal High-Masking MAE Efficiency Bound proving that masking at least 50% of 3D point/RGB-D patches (`nVis <= nMask`, `nVis + nMask = nTot`) guarantees `2 * nVis <= nTot` and at least 4x encoder self-attention reduction `4 * (nVis * nVis) <= nTot * nTot` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RNDP-MAE High-Masking 3D Autoencoder Encoder-Token Reduction Bound) (`0/0/0`):** exact arithmetic audit (`3a929f1b02488192`).
