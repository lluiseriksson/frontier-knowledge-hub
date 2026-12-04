# Benchmarking LLM Trading Agents on Multimodal Financial Data: Constructive Lean 4 Universal portfolio-NAV telescoping proving two-period signed returns `r1, r2` minus execution fees `f` update initial equity `nav0` with exact net profit `((nav0 + r1 + r2) - f) - nav0 = r1 + r2 - f`

- **Original Paper:** Jianing Hou, Yuting Song, Kun Gao, [arXiv:2612.01126](https://arxiv.org/abs/2612.01126)
- **Date (UTC):** 2026-12-04T09:45:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`088998e35aac8ced`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fin_trade_pnl_cons.py`](src/verify_fin_trade_pnl_cons.py), [`lean/FinTradePnlCons.lean`](lean/FinTradePnlCons.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianing Hou, Yuting Song, Kun Gao ([arXiv:2612.01126](https://arxiv.org/abs/2612.01126), *Benchmarking LLM Trading Agents on Multimodal Financial Data*) study Benchmarking LLM Trading Agents on Multimodal Financial Data.

## Our Verified Contribution

1. **Universal portfolio-NAV telescoping proving two-period signed returns `r1, r2` minus execution fees `f` update initial equity `nav0` with exact net profit `((nav0 + r1 + r2) - f) - nav0 = r1 + r2 - f` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multimodal Financial Trading-Agent Exact Net-PnL Telescoping) (Python `0/0/0`, `088998e35aac8ced`):** exact-Q/integer verification.
