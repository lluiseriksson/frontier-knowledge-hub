# Sweep #5386 — Efficient Generative Video Compression with Causal Latent Modeling: Constructive Lean 4 Universal Causal-Streaming Latency Bound proving that a causal codec with 1-frame delay strictly beats any bidirectional GOP buffer of size `g >= 2` across per-frame interval `tFr >= 1`: `1 * tFr < g * tFr` (`arXiv:2612.05520`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Chuqin Zhou, Xiaoyue Ling, Yunuo Chen, Yongqi Zhai, Jing Wang, Guo Lu ([arXiv:2612.05520](https://arxiv.org/abs/2612.05520))
- **Contribution:** `contributions/2026-12-04_causal-lat-vcomp-lean` (#5222)
- **Verification:** Python `0/0/0` (`109dac2b00779b7b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Causal-Streaming Latency Bound proving that a causal codec with 1-frame delay strictly beats any bidirectional GOP buffer of size `g >= 2` across per-frame interval `tFr >= 1`: `1 * tFr < g * tFr` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Causal Latent Video Compression Zero-Lookahead Streaming Latency Bound) (`0/0/0`):** exact arithmetic audit (`109dac2b00779b7b`).
