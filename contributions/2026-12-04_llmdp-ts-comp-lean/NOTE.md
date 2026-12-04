# LLMDP-U: Compiling LLM Reasoning into Persistent Time-Series Anomaly Detectors: Constructive Lean 4 Universal Compilation Amortization Break-Even proving that once compiled detector cost `cDet` satisfies `cDet + save = cLlm` and horizon `n` satisfies `cComp < n * save`, one-time compilation plus persistent execution strictly beats per-window LLM inference `cComp + n * cDet < n * cLlm`

- **Original Paper:** Ziqi Zhu, Guanghui Wang, Zhihao Lin, Hao Huang, Bing Zhu, Ziyuan Li, Yingli Liu, Zhendong Bei, Peiyang He, [arXiv:2612.05082](https://arxiv.org/abs/2612.05082)
- **Date (UTC):** 2026-12-04T19:00:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`712e3eadf870b7d3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_llmdp_ts_comp.py`](src/verify_llmdp_ts_comp.py), [`lean/LlmdpTsComp.lean`](lean/LlmdpTsComp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ziqi Zhu, Guanghui Wang, Zhihao Lin, Hao Huang, Bing Zhu, Ziyuan Li, Yingli Liu, Zhendong Bei, Peiyang He ([arXiv:2612.05082](https://arxiv.org/abs/2612.05082), *LLMDP-U: Compiling LLM Reasoning into Persistent Time-Series Anomaly Detectors*) study LLMDP-U: Compiling LLM Reasoning into Persistent Time-Series Anomaly Detectors.

## Our Verified Contribution

1. **Universal Compilation Amortization Break-Even proving that once compiled detector cost `cDet` satisfies `cDet + save = cLlm` and horizon `n` satisfies `cComp < n * save`, one-time compilation plus persistent execution strictly beats per-window LLM inference `cComp + n * cDet < n * cLlm` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLMDP-U Compiled Persistent Anomaly-Detector Amortization Break-Even Bound) (Python `0/0/0`, `712e3eadf870b7d3`):** exact-Q/integer verification.
