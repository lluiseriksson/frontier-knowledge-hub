# Ocula: Active Sparse Perception Makes Better Visual Encoders: Constructive Lean 4 Universal active-sparsity partition proving pruning at least one redundant visual patch (`1 <= nDrop`) in `nKeep + nDrop = nPatch` strictly reduces encoded token count (`nKeep < nPatch`)

- **Original Paper:** Bixing Wu, Chenghan Yang, Lihe Yang, Yujia Zhang, Xiaoyang Wu, Hengshuang Zhao, [arXiv:2612.02359](https://arxiv.org/abs/2612.02359)
- **Date (UTC):** 2026-12-04T09:44:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`03bf48008c54cf32`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ocula_active_sparse.py`](src/verify_ocula_active_sparse.py), [`lean/OculaActiveSparse.lean`](lean/OculaActiveSparse.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bixing Wu, Chenghan Yang, Lihe Yang, Yujia Zhang, Xiaoyang Wu, Hengshuang Zhao ([arXiv:2612.02359](https://arxiv.org/abs/2612.02359), *Ocula: Active Sparse Perception Makes Better Visual Encoders*) study Ocula: Active Sparse Perception Makes Better Visual Encoders.

## Our Verified Contribution

1. **Universal active-sparsity partition proving pruning at least one redundant visual patch (`1 <= nDrop`) in `nKeep + nDrop = nPatch` strictly reduces encoded token count (`nKeep < nPatch`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ocula Active Sparse-Perception Visual-Patch Pruning Law) (Python `0/0/0`, `03bf48008c54cf32`):** exact-Q/integer verification.
