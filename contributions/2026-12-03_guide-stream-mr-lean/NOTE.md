# Guide as You Go: Experience-Driven Streaming Guidance for Mathematical Reasoning: Constructive Lean 4 Universal early-correction savings proving catching a mathematical reasoning error at streaming step `k < T` prevents `1 <= T - k` compounding downstream steps (`k + (T - k) = T`)

- **Original Paper:** Rui Zou, [arXiv:2612.02997](https://arxiv.org/abs/2612.02997)
- **Date (UTC):** 2026-12-04T04:51:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0df4aae17e1f61e0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_guide_stream_mr.py`](src/verify_guide_stream_mr.py), [`lean/GuideStreamMr.lean`](lean/GuideStreamMr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rui Zou ([arXiv:2612.02997](https://arxiv.org/abs/2612.02997), *Guide as You Go: Experience-Driven Streaming Guidance for Mathematical Reasoning*) study Guide as You Go: Experience-Driven Streaming Guidance for Mathematical Reasoning.

## Our Verified Contribution

1. **Universal early-correction savings proving catching a mathematical reasoning error at streaming step `k < T` prevents `1 <= T - k` compounding downstream steps (`k + (T - k) = T`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Streaming Mathematical-Reasoning Guidance Early-Intervention Step Savings) (Python `0/0/0`, `0df4aae17e1f61e0`):** exact-Q/integer verification.
