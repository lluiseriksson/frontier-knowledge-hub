# XPool: A Zero-Redundancy, Near-Zero-Overhead Multi-Tier KV Pool for Sparse-Attention LLM Serving: Constructive Lean 4 Universal Zero-Redundancy Page-Migration Invariant proving promoting `d <= kCpu` KV pages from CPU to GPU tier preserves exact non-duplicated pool cardinality `(kGpu + d) + (kCpu - d) = kGpu + kCpu`

- **Original Paper:** DongHua Jiang, YuQing Yang, YangJia Hu, Wei Liu, Kai Liu, JianChen Zhu, [arXiv:2612.05921](https://arxiv.org/abs/2612.05921)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`385fcc4af6f17301`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xpool_kv_serv.py`](src/verify_xpool_kv_serv.py), [`lean/XpoolKvServ.lean`](lean/XpoolKvServ.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

DongHua Jiang, YuQing Yang, YangJia Hu, Wei Liu, Kai Liu, JianChen Zhu ([arXiv:2612.05921](https://arxiv.org/abs/2612.05921), *XPool: A Zero-Redundancy, Near-Zero-Overhead Multi-Tier KV Pool for Sparse-Attention LLM Serving*) study XPool: A Zero-Redundancy, Near-Zero-Overhead Multi-Tier KV Pool for Sparse-Attention LLM Serving.

## Our Verified Contribution

1. **Universal Zero-Redundancy Page-Migration Invariant proving promoting `d <= kCpu` KV pages from CPU to GPU tier preserves exact non-duplicated pool cardinality `(kGpu + d) + (kCpu - d) = kGpu + kCpu` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (XPool Zero-Redundancy Multi-Tier GPU-CPU KV-Pool Page Conservation) (Python `0/0/0`, `385fcc4af6f17301`):** exact-Q/integer verification.
