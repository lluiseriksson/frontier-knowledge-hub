# ENCORE Two-Stage Quantized Private Retrieval (PIR): Constructive Lean 4 Universal Two-Stage Quantized-PIR Bandwidth Dominance (bq*N + bf*K < bf*N) & Zero-Axiom [] 2-Bit (16x Raw / 12.8x Effective) Compression Kernel

- **Original Paper:** Yunki Kim, Sunpill Kim, Hyunjung Son, Jae Hong Seo, [arXiv:2612.03596](https://arxiv.org/abs/2612.03596)
- **Date (UTC):** 2026-12-03T15:43:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3b60d46eb8320b1b`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_encore_private_retrieval.py`](src/verify_encore_private_retrieval.py), [`lean/EncorePrivateRetrieval.lean`](lean/EncorePrivateRetrieval.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yunki Kim, Sunpill Kim, Hyunjung Son, and Jae Hong Seo ([arXiv:2612.03596](https://arxiv.org/abs/2612.03596), *ENCORE: Private Retrieval Beyond Vector Similarity*) combine 2-bit quantized first-stage PIR (12.6-13.0x smaller DB) with second-stage cross-encoder reranking to achieve 94-109% of non-private nDCG@10.

## Our Verified Contribution

1. **Universal Two-Stage Quantized-PIR Bandwidth Dominance (`bf*K < (bf - bq)*N -> bq*N + bf*K < bf*N`) & Zero-Axiom `[]` `FP32 -> 2-bit` (`16x` raw, `12.8x` effective in `[12.6, 13.0]`) Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact communication threshold.
2. **Exact-Q 2-Bit Compression & 2-Stage PIR Bandwidth Audit (Python `0/0/0`):** checks `16x` raw, `12.8x` effective, and `2640 < 32000`.
