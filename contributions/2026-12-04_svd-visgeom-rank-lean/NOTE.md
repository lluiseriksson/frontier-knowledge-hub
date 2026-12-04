# Singular Value Decomposition for Visual Geometry Model Compression: Constructive Lean 4 Universal SVD square-layer compression proving whenever truncated rank satisfies `2 * r < d` for `1 <= d`, factorized storage `r * (d + d)` strictly reduces weights relative to dense `d * d` (`r * (d + d) < d * d`)

- **Original Paper:** Yusen Peng, Haoxuan Wang, Jiachen Tao, Yasutomo Kawanishi, Yan Yan, [arXiv:2612.00946](https://arxiv.org/abs/2612.00946)
- **Date (UTC):** 2026-12-04T12:05:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6f63b9550c39271c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_svd_visgeom_rank.py`](src/verify_svd_visgeom_rank.py), [`lean/SvdVisgeomRank.lean`](lean/SvdVisgeomRank.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yusen Peng, Haoxuan Wang, Jiachen Tao, Yasutomo Kawanishi, Yan Yan ([arXiv:2612.00946](https://arxiv.org/abs/2612.00946), *Singular Value Decomposition for Visual Geometry Model Compression*) study Singular Value Decomposition for Visual Geometry Model Compression.

## Our Verified Contribution

1. **Universal SVD square-layer compression proving whenever truncated rank satisfies `2 * r < d` for `1 <= d`, factorized storage `r * (d + d)` strictly reduces weights relative to dense `d * d` (`r * (d + d) < d * d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SVD Visual-Geometry Model Low-Rank Compression Dominance) (Python `0/0/0`, `6f63b9550c39271c`):** exact-Q/integer verification.
