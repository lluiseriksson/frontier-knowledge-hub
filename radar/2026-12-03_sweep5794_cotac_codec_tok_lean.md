# Sweep #5794 — CoTAC: Codec-Prior-Guided Token Triage and Compression for Streaming Video Understanding: Constructive Lean 4 Universal Frame-Stream Token Savings proving triaging `1 <= kDrop` redundant codec tokens per frame across `1 <= F` video frames strictly reduces downstream VLM token count `F * kKeep < F * (kKeep + kDrop)` with exact savings `F * kDrop` (`arXiv:2612.05248`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Yinghao Zeng, Qianyu Wang, Yuanchao Bai, Junjun Jiang, Xianming Liu ([arXiv:2612.05248](https://arxiv.org/abs/2612.05248))
- **Contribution:** `contributions/2026-12-04_cotac-codec-tok-lean` (#5618)
- **Verification:** Python `0/0/0` (`e274f3f7ee23df86`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Frame-Stream Token Savings proving triaging `1 <= kDrop` redundant codec tokens per frame across `1 <= F` video frames strictly reduces downstream VLM token count `F * kKeep < F * (kKeep + kDrop)` with exact savings `F * kDrop` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CoTAC Streaming-Video Codec Token-Triage Compression Law) (`0/0/0`):** exact arithmetic audit (`e274f3f7ee23df86`).
