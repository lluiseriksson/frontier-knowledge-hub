# LOON: Efficient Self-Speculative Decoding for Looped Language Models on Mobile NPUs: Constructive Lean 4 Universal Self-Speculative Throughput Gain proving accepting `kAcc >= 1` looped-draft tokens across `p >= 1` verification passes strictly beats 1-token-per-pass autoregressive output `p < p * (kAcc + 1)`

- **Original Paper:** Zhe Dong, Guanyu Cai, Jiliang Wang, [arXiv:2612.05572](https://arxiv.org/abs/2612.05572)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7e61fa3216b1d032`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_loon_self_spec.py`](src/verify_loon_self_spec.py), [`lean/LoonSelfSpec.lean`](lean/LoonSelfSpec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhe Dong, Guanyu Cai, Jiliang Wang ([arXiv:2612.05572](https://arxiv.org/abs/2612.05572), *LOON: Efficient Self-Speculative Decoding for Looped Language Models on Mobile NPUs*) study LOON: Efficient Self-Speculative Decoding for Looped Language Models on Mobile NPUs.

## Our Verified Contribution

1. **Universal Self-Speculative Throughput Gain proving accepting `kAcc >= 1` looped-draft tokens across `p >= 1` verification passes strictly beats 1-token-per-pass autoregressive output `p < p * (kAcc + 1)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LOON Self-Speculative Looped-LM Decoding Token Yield Bound) (Python `0/0/0`, `7e61fa3216b1d032`):** exact-Q/integer verification.
