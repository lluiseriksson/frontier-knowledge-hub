# Analyzing RV32/RV64 Trade-offs for FreeRTOS Latency on 8-Stage RISC-V Soft Processors: Constructive Lean 4 Algorithmic Complexity-Precision Tradeoff

- **Original Paper:** Hyunwoo Kang, Geonwoo Yu, Jongwon Kim et al., [arXiv:2608.00353](https://arxiv.org/abs/2608.00353)
- **Date (UTC):** 2026-12-10T20:03:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cade6ecb56d64d3c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_analyzing_trade_offs_freer_00353.py`](src/verify_analyzing_trade_offs_freer_00353.py), [`lean/AnalyzingTradeOffsFreer00353.lean`](lean/AnalyzingTradeOffsFreer00353.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hyunwoo Kang, Geonwoo Yu, Jongwon Kim et al. ([arXiv:2608.00353](https://arxiv.org/abs/2608.00353), *Analyzing RV32/RV64 Trade-offs for FreeRTOS Latency on 8-Stage RISC-V Soft Processors*) present results in cs.AR.

## Our Verified Contribution

1. **Universal Algorithmic Complexity-Precision Tradeoff (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `cade6ecb56d64d3c`):** exact rational/integer verification.
