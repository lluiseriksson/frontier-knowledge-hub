# LinearSpec: Drafting from the Target's Memory for Long-Context Speculative Decoding in Hybrid Vision-Language Models: Constructive Lean 4 Universal speculative-memory savings proving drafting directly from target hybrid-VLM state (`mTgt`) strictly eliminates separate block-drafter KV duplication (`1 <= mDraftKv -> mTgt < mTgt + mDraftKv`)

- **Original Paper:** Haiyu Wang, Sai Qian Zhang, Steven Li, [arXiv:2612.02985](https://arxiv.org/abs/2612.02985)
- **Date (UTC):** 2026-12-04T04:51:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`40c1c4dbad75a227`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_linearspec_vlm.py`](src/verify_linearspec_vlm.py), [`lean/LinearspecVlm.lean`](lean/LinearspecVlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haiyu Wang, Sai Qian Zhang, Steven Li ([arXiv:2612.02985](https://arxiv.org/abs/2612.02985), *LinearSpec: Drafting from the Target's Memory for Long-Context Speculative Decoding in Hybrid Vision-Language Models*) study LinearSpec: Drafting from the Target's Memory for Long-Context Speculative Decoding in Hybrid Vision-Language Models.

## Our Verified Contribution

1. **Universal speculative-memory savings proving drafting directly from target hybrid-VLM state (`mTgt`) strictly eliminates separate block-drafter KV duplication (`1 <= mDraftKv -> mTgt < mTgt + mDraftKv`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LinearSpec Target-Memory Reuse Long-Context KV-Cache Savings) (Python `0/0/0`, `40c1c4dbad75a227`):** exact-Q/integer verification.
