# Sweep #5746 — Not All Tokens Are Worth Seeing: The Role of Background Tokens in Object-Centric Video Reasoning: Constructive Lean 4 Universal Background-Token Pruning Savings proving keeping `kFg < nTot` object-centric tokens per frame across `F >= 1` video frames strictly cuts visual sequence tokens `F * kFg < F * nTot` by exact discarded background tokens `F * (nTot - kFg)` (`arXiv:2612.06293`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Saman Motamed, Minghao Chen, Luc Van Gool, Iro Laina ([arXiv:2612.06293](https://arxiv.org/abs/2612.06293))
- **Contribution:** `contributions/2026-12-04_bg-tok-obj-vid-lean` (#5570)
- **Verification:** Python `0/0/0` (`6d6f1ceadcf45c50`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Background-Token Pruning Savings proving keeping `kFg < nTot` object-centric tokens per frame across `F >= 1` video frames strictly cuts visual sequence tokens `F * kFg < F * nTot` by exact discarded background tokens `F * (nTot - kFg)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Object-Centric Video Reasoning Foreground-vs-Background Token Pruning) (`0/0/0`):** exact arithmetic audit (`6d6f1ceadcf45c50`).
