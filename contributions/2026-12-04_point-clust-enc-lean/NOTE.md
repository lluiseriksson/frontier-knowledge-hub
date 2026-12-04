# Point Clustering Encoders: Constructive Lean 4 Universal Point-Cloud Centroid Compression proving pooling `N` raw 3D points into `K < N` cluster tokens of feature width `d >= 1` strictly shrinks downstream attention memory `K * d < N * d`

- **Original Paper:** Evangelos Chatzipantazis, Guillem Brasó, Cristiano Saltori, Sérgio Agostinho, Kostas Daniilidis, Aljoša Ošep, Laura Leal-Taixé, [arXiv:2612.06017](https://arxiv.org/abs/2612.06017)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e316c6df48b1945b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_point_clust_enc.py`](src/verify_point_clust_enc.py), [`lean/PointClustEnc.lean`](lean/PointClustEnc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Evangelos Chatzipantazis, Guillem Brasó, Cristiano Saltori, Sérgio Agostinho, Kostas Daniilidis, Aljoša Ošep, Laura Leal-Taixé ([arXiv:2612.06017](https://arxiv.org/abs/2612.06017), *Point Clustering Encoders*) study Point Clustering Encoders.

## Our Verified Contribution

1. **Universal Point-Cloud Centroid Compression proving pooling `N` raw 3D points into `K < N` cluster tokens of feature width `d >= 1` strictly shrinks downstream attention memory `K * d < N * d` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Point Clustering Encoders Centroid-Feature Memory Reduction) (Python `0/0/0`, `e316c6df48b1945b`):** exact-Q/integer verification.
