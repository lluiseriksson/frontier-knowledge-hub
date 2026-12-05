# High-dimensional instrumental variable tests with clustered data: Constructive Lean 4 Universal Cluster-Sample Strict Gap proving `2 <= gCl` independent clusters each of size `2 <= mCl` yield total observations `gCl * mCl` strictly exceeding both cluster count and cluster size (`gCl < gCl * mCl ∧ mCl < gCl * mCl`).

- **Original Paper:** Ziyuan Huo, Jingtong Wu, Xu Guo, [arXiv:2612.04992](https://arxiv.org/abs/2612.04992)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c3fd9baf79d05f6b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hd_iv_clust.py`](src/verify_hd_iv_clust.py), [`lean/HdIvClust.lean`](lean/HdIvClust.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ziyuan Huo, Jingtong Wu, Xu Guo ([arXiv:2612.04992](https://arxiv.org/abs/2612.04992), *High-dimensional instrumental variable tests with clustered data*) study High-dimensional instrumental variable tests with clustered data.

## Our Verified Contribution

1. **Universal Cluster-Sample Strict Gap proving `2 <= gCl` independent clusters each of size `2 <= mCl` yield total observations `gCl * mCl` strictly exceeding both cluster count and cluster size (`gCl < gCl * mCl ∧ mCl < gCl * mCl`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Clustered Instrumental-Variable Effective Cluster vs Total Sample Bound) (Python `0/0/0`, `c3fd9baf79d05f6b`):** exact-Q/integer verification.
