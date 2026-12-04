# Sweep #5064 — LLMDP-U: Compiling LLM Reasoning into Persistent Time-Series Anomaly Detectors: Constructive Lean 4 Universal Compilation Amortization Break-Even proving that once compiled detector cost `cDet` satisfies `cDet + save = cLlm` and horizon `n` satisfies `cComp < n * save`, one-time compilation plus persistent execution strictly beats per-window LLM inference `cComp + n * cDet < n * cLlm` (`arXiv:2612.05082`)

- **Date (UTC):** 2026-12-04T19:00:09Z
- **Original author(s):** Ziqi Zhu, Guanghui Wang, Zhihao Lin, Hao Huang, Bing Zhu, Ziyuan Li, Yingli Liu, Zhendong Bei, Peiyang He ([arXiv:2612.05082](https://arxiv.org/abs/2612.05082))
- **Contribution:** `contributions/2026-12-04_llmdp-ts-comp-lean` (#4918)
- **Verification:** Python `0/0/0` (`712e3eadf870b7d3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Compilation Amortization Break-Even proving that once compiled detector cost `cDet` satisfies `cDet + save = cLlm` and horizon `n` satisfies `cComp < n * save`, one-time compilation plus persistent execution strictly beats per-window LLM inference `cComp + n * cDet < n * cLlm` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LLMDP-U Compiled Persistent Anomaly-Detector Amortization Break-Even Bound) (`0/0/0`):** exact arithmetic audit (`712e3eadf870b7d3`).
