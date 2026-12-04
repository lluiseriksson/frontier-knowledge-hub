# Sweep #5622 — Point Clustering Encoders: Constructive Lean 4 Universal Point-Cloud Centroid Compression proving pooling `N` raw 3D points into `K < N` cluster tokens of feature width `d >= 1` strictly shrinks downstream attention memory `K * d < N * d` (`arXiv:2612.06017`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Evangelos Chatzipantazis, Guillem Brasó, Cristiano Saltori, Sérgio Agostinho, Kostas Daniilidis, Aljoša Ošep, Laura Leal-Taixé ([arXiv:2612.06017](https://arxiv.org/abs/2612.06017))
- **Contribution:** `contributions/2026-12-04_point-clust-enc-lean` (#5458)
- **Verification:** Python `0/0/0` (`e316c6df48b1945b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Point-Cloud Centroid Compression proving pooling `N` raw 3D points into `K < N` cluster tokens of feature width `d >= 1` strictly shrinks downstream attention memory `K * d < N * d` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Point Clustering Encoders Centroid-Feature Memory Reduction) (`0/0/0`):** exact arithmetic audit (`e316c6df48b1945b`).
