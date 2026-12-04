# Sweep #5309 — SemCDCL: Conflict-Driven Semantic Backjumping for Efficient Language Model Reasoning: Constructive Lean 4 Universal Backjump-vs-Chronological Dominance proving jumping directly from conflict level `dCur` back to asserting level `dJump` with `2 <= dCur - dJump` strictly skips `dCur - dJump - 1 >= 1` wasted chronological backtrack steps (`dJump < dCur - 1`) (`arXiv:2612.05374`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Jia Song, Chaoyang Zhang, Wei Liu, Xiang Li, Lei Wang ([arXiv:2612.05374](https://arxiv.org/abs/2612.05374))
- **Contribution:** `contributions/2026-12-04_semcdcl-backjump-lean` (#5145)
- **Verification:** Python `0/0/0` (`704c68c47f80c3c3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Backjump-vs-Chronological Dominance proving jumping directly from conflict level `dCur` back to asserting level `dJump` with `2 <= dCur - dJump` strictly skips `dCur - dJump - 1 >= 1` wasted chronological backtrack steps (`dJump < dCur - 1`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SemCDCL Conflict-Driven Semantic Backjumping Non-Chronological Rollback Bound) (`0/0/0`):** exact arithmetic audit (`704c68c47f80c3c3`).
