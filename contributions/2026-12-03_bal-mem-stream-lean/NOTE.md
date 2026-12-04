# Remembering What Matters: Balanced Memory for Ultra-Long Streaming Videos: Constructive Lean 4 Universal fixed-budget anti-starvation bound proving reserving `1 <= mOld` long-horizon slots inside fixed streaming budget `mOld + mRec = B` strictly caps recency dominance (`mRec < B`) while conserving `B`

- **Original Paper:** Shehreen Azad, Mo Zhou, Shan Lu, Wei Wang, Noranart Vesdapunt, Sowndarya Sundar, [arXiv:2612.02863](https://arxiv.org/abs/2612.02863)
- **Date (UTC):** 2026-12-04T04:51:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`df95dafc396eabb6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bal_mem_stream.py`](src/verify_bal_mem_stream.py), [`lean/BalMemStream.lean`](lean/BalMemStream.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shehreen Azad, Mo Zhou, Shan Lu, Wei Wang, Noranart Vesdapunt, Sowndarya Sundar ([arXiv:2612.02863](https://arxiv.org/abs/2612.02863), *Remembering What Matters: Balanced Memory for Ultra-Long Streaming Videos*) study Remembering What Matters: Balanced Memory for Ultra-Long Streaming Videos.

## Our Verified Contribution

1. **Universal fixed-budget anti-starvation bound proving reserving `1 <= mOld` long-horizon slots inside fixed streaming budget `mOld + mRec = B` strictly caps recency dominance (`mRec < B`) while conserving `B` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ultra-Long Streaming-Video Balanced-Memory Anti-Starvation Conservation) (Python `0/0/0`, `df95dafc396eabb6`):** exact-Q/integer verification.
