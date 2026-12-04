# Sweep #4309 — Speculate Wide, Answer Narrow: Lossless Speculative Tool Execution for Reasoning Agents: Constructive Lean 4 Universal speculative-parallelism speedup proving dispatching two positive-latency tool calls (`1 <= t1`, `1 <= t2`) in parallel completes strictly faster than sequential execution (`max t1 t2 < t1 + t2`) (`arXiv:2612.00940`)

- **Date (UTC):** 2026-12-04T12:05:30Z
- **Original author(s):** Zihe Song, Wenting Zhao, Ye Liu, Yuanjie Zhu, Weizhi Zhang, Liangwei Yang ([arXiv:2612.00940](https://arxiv.org/abs/2612.00940))
- **Contribution:** `contributions/2026-12-04_specwide-tool-lat-lean` (#4206)
- **Verification:** Python `0/0/0` (`9ed9591ed0b40c63`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal speculative-parallelism speedup proving dispatching two positive-latency tool calls (`1 <= t1`, `1 <= t2`) in parallel completes strictly faster than sequential execution (`max t1 t2 < t1 + t2`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Speculate-Wide Lossless Parallel Tool-Execution Latency Dominance) (`0/0/0`):** exact arithmetic audit (`9ed9591ed0b40c63`).
