# Sweep #4929 — A Token Rendering Perspective on Large Language Model Unlearning: Constructive Lean 4 Universal Retain-Forget Token Conservation proving partitioning rendered output tokens into retained utility `nRet` and suppressed forget-set `nFgt` (`nRet + nFgt = nTot`) enforces `nRet <= nTot ∧ nTot - nRet = nFgt` (`arXiv:2612.04837`)

- **Date (UTC):** 2026-12-04T18:59:20Z
- **Original author(s):** Hui Zhang, Wenxing Chen, Xiaojing Chen, Ming Jin, Aming Wu, Wan Jiang, Richang Hong ([arXiv:2612.04837](https://arxiv.org/abs/2612.04837))
- **Contribution:** `contributions/2026-12-04_tok-render-unlrn-lean` (#4783)
- **Verification:** Python `0/0/0` (`dd59f51778b496ee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Retain-Forget Token Conservation proving partitioning rendered output tokens into retained utility `nRet` and suppressed forget-set `nFgt` (`nRet + nFgt = nTot`) enforces `nRet <= nTot ∧ nTot - nRet = nFgt` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Token-Rendering LLM Unlearning Retain-vs-Forget Partition Conservation) (`0/0/0`):** exact arithmetic audit (`dd59f51778b496ee`).
