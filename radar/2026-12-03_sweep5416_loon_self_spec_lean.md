# Sweep #5416 — LOON: Efficient Self-Speculative Decoding for Looped Language Models on Mobile NPUs: Constructive Lean 4 Universal Self-Speculative Throughput Gain proving accepting `kAcc >= 1` looped-draft tokens across `p >= 1` verification passes strictly beats 1-token-per-pass autoregressive output `p < p * (kAcc + 1)` (`arXiv:2612.05572`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Zhe Dong, Guanyu Cai, Jiliang Wang ([arXiv:2612.05572](https://arxiv.org/abs/2612.05572))
- **Contribution:** `contributions/2026-12-04_loon-self-spec-lean` (#5252)
- **Verification:** Python `0/0/0` (`7e61fa3216b1d032`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Self-Speculative Throughput Gain proving accepting `kAcc >= 1` looped-draft tokens across `p >= 1` verification passes strictly beats 1-token-per-pass autoregressive output `p < p * (kAcc + 1)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LOON Self-Speculative Looped-LM Decoding Token Yield Bound) (`0/0/0`):** exact arithmetic audit (`7e61fa3216b1d032`).
