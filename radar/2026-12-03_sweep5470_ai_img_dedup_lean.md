# Sweep #5470 — High-Efficient Deduplication for Cloud-Native AI Container Images: Constructive Lean 4 Universal Chunk-Deduplication Savings proving storing `u < tot` unique content-addressed chunks of block size `b >= 1` strictly shrinks storage `u * b < tot * b` with exact reclaimed space `(tot - u) * b` (`arXiv:2612.05677`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Shupie Lin, Zhengzhi Xin, Jingxin Hu, Yuhang Pei, Mingyang Liu, Congming Gao, Jiwu Shu ([arXiv:2612.05677](https://arxiv.org/abs/2612.05677))
- **Contribution:** `contributions/2026-12-04_ai-img-dedup-lean` (#5306)
- **Verification:** Python `0/0/0` (`be044b74ab673ba9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Chunk-Deduplication Savings proving storing `u < tot` unique content-addressed chunks of block size `b >= 1` strictly shrinks storage `u * b < tot * b` with exact reclaimed space `(tot - u) * b` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Cloud-Native AI Container Chunk-Deduplication Storage Savings) (`0/0/0`):** exact arithmetic audit (`be044b74ab673ba9`).
