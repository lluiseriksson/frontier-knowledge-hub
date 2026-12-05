# Sweep #5787 — A Survey of Large Language Model Quantization: Representation, Optimization, System, Evaluation, Application and Frontier: Constructive Lean 4 Universal Quantized Footprint Reduction proving quantizing `1 <= P` parameters from `bFP` to `bQ < bFP` bits strictly cuts model memory `P * bQ < P * bFP` by exact savings `P * (bFP - bQ)` (`arXiv:2612.04985`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Haotian Gao, Feng Zhang, Changya Li, Guanghua Yu, Yutong Tian, Xiaotong Zhang, Hong Yu, Han Liu ([arXiv:2612.04985](https://arxiv.org/abs/2612.04985))
- **Contribution:** `contributions/2026-12-04_llm-quant-survey-lean` (#5611)
- **Verification:** Python `0/0/0` (`919d95b401368c95`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Quantized Footprint Reduction proving quantizing `1 <= P` parameters from `bFP` to `bQ < bFP` bits strictly cuts model memory `P * bQ < P * bFP` by exact savings `P * (bFP - bQ)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LLM Quantization Bit-Width Memory-Footprint Conservation Law) (`0/0/0`):** exact arithmetic audit (`919d95b401368c95`).
