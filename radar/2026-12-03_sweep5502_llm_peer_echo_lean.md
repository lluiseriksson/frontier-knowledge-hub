# Sweep #5502 — Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages: Constructive Lean 4 Universal Shared-Error Overlap Conservation proving two review stages with errors `e1, e2` sharing `eSh <= min e1 e2` echo errors satisfy unique-error count `e1 + e2 - eSh >= max e1 e2` and exact recovery `(e1 + e2 - eSh) + eSh = e1 + e2` (`arXiv:2612.05742`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Yuxiang Wei, Sherry Ruan, Liwei Jiang, Qizhen Lan, Jonas Mueller ([arXiv:2612.05742](https://arxiv.org/abs/2612.05742))
- **Contribution:** `contributions/2026-12-04_llm-peer-echo-lean` (#5338)
- **Verification:** Python `0/0/0` (`a99725c01ca44298`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Shared-Error Overlap Conservation proving two review stages with errors `e1, e2` sharing `eSh <= min e1 e2` echo errors satisfy unique-error count `e1 + e2 - eSh >= max e1 e2` and exact recovery `(e1 + e2 - eSh) + eSh = e1 + e2` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LLM Peer-Review Shared-Error Inclusion-Exclusion Conservation) (`0/0/0`):** exact arithmetic audit (`a99725c01ca44298`).
