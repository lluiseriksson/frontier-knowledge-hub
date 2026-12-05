# Sweep #5792 — Lookahead Bias in Large Language Models: Measurement and Mitigation: Constructive Lean 4 Universal Out-of-Sample Temporal Separation proving a training timestamp `tTrain <= tCut` strictly precedes any post-cutoff test date `tCut < tTest`, with exact horizon decomposition `(tCut - tTrain) + (tTest - tCut) = tTest - tTrain` (`arXiv:2612.05165`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Joseph Engelberg, Songrun He, Linying Lv, Asaf Manela, William Mullins, Luka Vulicevic, Jimmy Wu ([arXiv:2612.05165](https://arxiv.org/abs/2612.05165))
- **Contribution:** `contributions/2026-12-04_llm-lookahead-fin-lean` (#5616)
- **Verification:** Python `0/0/0` (`7a5b78d1f70f8daf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Out-of-Sample Temporal Separation proving a training timestamp `tTrain <= tCut` strictly precedes any post-cutoff test date `tCut < tTest`, with exact horizon decomposition `(tCut - tTrain) + (tTest - tCut) = tTest - tTrain` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LLM Financial Lookahead-Bias Temporal Cutoff Separation Law) (`0/0/0`):** exact arithmetic audit (`7a5b78d1f70f8daf`).
