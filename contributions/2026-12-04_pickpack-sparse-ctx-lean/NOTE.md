# PickPack: Scaling Context Extension To Millions Of Tokens With Sparse Attention: Constructive Lean 4 Universal sparse-context speedup proving attending only to top packed context blocks (`kBlk < nCtx`) strictly reduces attention work across `1 <= Q` query tokens (`Q * kBlk < Q * nCtx`)

- **Original Paper:** Kumar Krishna Agrawal, Vihaan Thaker, Keshaw Ranjan, Prithvi Dixit, Aditya Desai, [arXiv:2612.01902](https://arxiv.org/abs/2612.01902)
- **Date (UTC):** 2026-12-04T09:44:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b23afa143117ffbe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pickpack_sparse_ctx.py`](src/verify_pickpack_sparse_ctx.py), [`lean/PickpackSparseCtx.lean`](lean/PickpackSparseCtx.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kumar Krishna Agrawal, Vihaan Thaker, Keshaw Ranjan, Prithvi Dixit, Aditya Desai ([arXiv:2612.01902](https://arxiv.org/abs/2612.01902), *PickPack: Scaling Context Extension To Millions Of Tokens With Sparse Attention*) study PickPack: Scaling Context Extension To Millions Of Tokens With Sparse Attention.

## Our Verified Contribution

1. **Universal sparse-context speedup proving attending only to top packed context blocks (`kBlk < nCtx`) strictly reduces attention work across `1 <= Q` query tokens (`Q * kBlk < Q * nCtx`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PickPack Million-Token Sparse-Attention Block-Selection Dominance) (Python `0/0/0`, `b23afa143117ffbe`):** exact-Q/integer verification.
