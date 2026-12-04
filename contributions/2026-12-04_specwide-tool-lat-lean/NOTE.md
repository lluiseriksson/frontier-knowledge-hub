# Speculate Wide, Answer Narrow: Lossless Speculative Tool Execution for Reasoning Agents: Constructive Lean 4 Universal speculative-parallelism speedup proving dispatching two positive-latency tool calls (`1 <= t1`, `1 <= t2`) in parallel completes strictly faster than sequential execution (`max t1 t2 < t1 + t2`)

- **Original Paper:** Zihe Song, Wenting Zhao, Ye Liu, Yuanjie Zhu, Weizhi Zhang, Liangwei Yang, [arXiv:2612.00940](https://arxiv.org/abs/2612.00940)
- **Date (UTC):** 2026-12-04T12:05:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9ed9591ed0b40c63`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_specwide_tool_lat.py`](src/verify_specwide_tool_lat.py), [`lean/SpecwideToolLat.lean`](lean/SpecwideToolLat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zihe Song, Wenting Zhao, Ye Liu, Yuanjie Zhu, Weizhi Zhang, Liangwei Yang ([arXiv:2612.00940](https://arxiv.org/abs/2612.00940), *Speculate Wide, Answer Narrow: Lossless Speculative Tool Execution for Reasoning Agents*) study Speculate Wide, Answer Narrow: Lossless Speculative Tool Execution for Reasoning Agents.

## Our Verified Contribution

1. **Universal speculative-parallelism speedup proving dispatching two positive-latency tool calls (`1 <= t1`, `1 <= t2`) in parallel completes strictly faster than sequential execution (`max t1 t2 < t1 + t2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Speculate-Wide Lossless Parallel Tool-Execution Latency Dominance) (Python `0/0/0`, `9ed9591ed0b40c63`):** exact-Q/integer verification.
