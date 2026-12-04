# Sweep #5141 — DECoR: Boosting Coding LLMs Through Disciplined and Scalable Code Pre-Training Data Comment Rewriting: Constructive Lean 4 Universal Comment-Rewrite Code-Invariance proving replacing comment tokens `cOld` with disciplined rewritten comments `cNew` while preserving executable code tokens `nCode` (`nCode + cOld = tOld`, `nCode + cNew = tNew`) strictly conserves `tNew - cNew = tOld - cOld` (`arXiv:2612.05203`)

- **Date (UTC):** 2026-12-04T19:00:32Z
- **Original author(s):** Haau-Sing Li, Ruizhe Jiang, Yongchi Zhao, Xiaosen Zheng, Man Ho Lam, Hongxin Li, Junhang Cheng, Tianyu Zheng, Jian Yang, Bryan Dai ([arXiv:2612.05203](https://arxiv.org/abs/2612.05203))
- **Contribution:** `contributions/2026-12-04_decor-code-comm-lean` (#4995)
- **Verification:** Python `0/0/0` (`53971158f285eed3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Comment-Rewrite Code-Invariance proving replacing comment tokens `cOld` with disciplined rewritten comments `cNew` while preserving executable code tokens `nCode` (`nCode + cOld = tOld`, `nCode + cNew = tNew`) strictly conserves `tNew - cNew = tOld - cOld` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DECoR Code-Comment Rewriting Executable-Code Token Invariance) (`0/0/0`):** exact arithmetic audit (`53971158f285eed3`).
