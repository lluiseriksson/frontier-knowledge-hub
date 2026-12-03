# AttnEx: Sparse-Attention Indexing with Per-Layer Head Allocation and Streaming Top-k: Constructive Lean 4 Universal Per-Layer Heterogeneous Head-Budget Dominance & Top-k KV Read Savings

- **Original Paper:** Dongfang Zhao, [arXiv:2612.01233](https://arxiv.org/abs/2612.01233)
- **Date (UTC):** 2026-12-03T17:03:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4f8989d6b27c09f5`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_attnex_sparse_idx.py`](src/verify_attnex_sparse_idx.py), [`lean/AttnexSparseIdx.lean`](lean/AttnexSparseIdx.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dongfang Zhao ([arXiv:2612.01233](https://arxiv.org/abs/2612.01233), *AttnEx: Sparse-Attention Indexing with Per-Layer Head Allocation and Streaming Top-k*) accelerate long-context trainable sparse attention via heterogeneous per-layer indexer head allocation and streaming top-k selection.

## Our Verified Contribution

1. **Universal Per-Layer Heterogeneous Head-Budget Dominance & Top-k KV Read Savings (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer Head-Budget Savings & Streaming Top-k Audit (Python `0/0/0`, `4f8989d6b27c09f5`):** exact-Q/integer verification.
