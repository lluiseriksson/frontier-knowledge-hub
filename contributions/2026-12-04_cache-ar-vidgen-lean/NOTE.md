# What to Cache for Consistent Autoregressive Video Generation: Constructive Lean 4 Universal Selective-Video-Cache Capacity Bound proving anchor-frame slots `kAnc` plus rolling-recent slots `kRec` inside budget `kAnc + kRec <= kCap` guarantee bounded memory `kAnc <= kCap ∧ kRec <= kCap - kAnc`

- **Original Paper:** Yishan Huang, Xiaoxi Liang, Haonan An, Jiasheng Zhang, Renlong Chen, [arXiv:2612.04959](https://arxiv.org/abs/2612.04959)
- **Date (UTC):** 2026-12-04T18:59:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`865b1f04046d852f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cache_ar_vidgen.py`](src/verify_cache_ar_vidgen.py), [`lean/CacheArVidgen.lean`](lean/CacheArVidgen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yishan Huang, Xiaoxi Liang, Haonan An, Jiasheng Zhang, Renlong Chen ([arXiv:2612.04959](https://arxiv.org/abs/2612.04959), *What to Cache for Consistent Autoregressive Video Generation*) study What to Cache for Consistent Autoregressive Video Generation.

## Our Verified Contribution

1. **Universal Selective-Video-Cache Capacity Bound proving anchor-frame slots `kAnc` plus rolling-recent slots `kRec` inside budget `kAnc + kRec <= kCap` guarantee bounded memory `kAnc <= kCap ∧ kRec <= kCap - kAnc` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Autoregressive Video Generation Selective Anchor-Plus-Recent KV-Cache Bound) (Python `0/0/0`, `865b1f04046d852f`):** exact-Q/integer verification.
