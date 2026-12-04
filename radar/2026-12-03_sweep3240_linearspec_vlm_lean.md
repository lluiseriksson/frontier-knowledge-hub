# Sweep #3240 — LinearSpec: Drafting from the Target's Memory for Long-Context Speculative Decoding in Hybrid Vision-Language Models: Constructive Lean 4 Universal speculative-memory savings proving drafting directly from target hybrid-VLM state (`mTgt`) strictly eliminates separate block-drafter KV duplication (`1 <= mDraftKv -> mTgt < mTgt + mDraftKv`) (`arXiv:2612.02985`)

- **Date (UTC):** 2026-12-04T04:51:28Z
- **Original author(s):** Haiyu Wang, Sai Qian Zhang, Steven Li ([arXiv:2612.02985](https://arxiv.org/abs/2612.02985))
- **Contribution:** `contributions/2026-12-03_linearspec-vlm-lean` (#3149)
- **Verification:** Python `0/0/0` (`40c1c4dbad75a227`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal speculative-memory savings proving drafting directly from target hybrid-VLM state (`mTgt`) strictly eliminates separate block-drafter KV duplication (`1 <= mDraftKv -> mTgt < mTgt + mDraftKv`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LinearSpec Target-Memory Reuse Long-Context KV-Cache Savings) (`0/0/0`):** exact arithmetic audit (`40c1c4dbad75a227`).
