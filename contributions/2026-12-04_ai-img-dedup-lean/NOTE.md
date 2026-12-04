# High-Efficient Deduplication for Cloud-Native AI Container Images: Constructive Lean 4 Universal Chunk-Deduplication Savings proving storing `u < tot` unique content-addressed chunks of block size `b >= 1` strictly shrinks storage `u * b < tot * b` with exact reclaimed space `(tot - u) * b`

- **Original Paper:** Shupie Lin, Zhengzhi Xin, Jingxin Hu, Yuhang Pei, Mingyang Liu, Congming Gao, Jiwu Shu, [arXiv:2612.05677](https://arxiv.org/abs/2612.05677)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`be044b74ab673ba9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ai_img_dedup.py`](src/verify_ai_img_dedup.py), [`lean/AiImgDedup.lean`](lean/AiImgDedup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shupie Lin, Zhengzhi Xin, Jingxin Hu, Yuhang Pei, Mingyang Liu, Congming Gao, Jiwu Shu ([arXiv:2612.05677](https://arxiv.org/abs/2612.05677), *High-Efficient Deduplication for Cloud-Native AI Container Images*) study High-Efficient Deduplication for Cloud-Native AI Container Images.

## Our Verified Contribution

1. **Universal Chunk-Deduplication Savings proving storing `u < tot` unique content-addressed chunks of block size `b >= 1` strictly shrinks storage `u * b < tot * b` with exact reclaimed space `(tot - u) * b` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cloud-Native AI Container Chunk-Deduplication Storage Savings) (Python `0/0/0`, `be044b74ab673ba9`):** exact-Q/integer verification.
