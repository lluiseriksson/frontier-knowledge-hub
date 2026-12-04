# Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages: Constructive Lean 4 Universal Shared-Error Overlap Conservation proving two review stages with errors `e1, e2` sharing `eSh <= min e1 e2` echo errors satisfy unique-error count `e1 + e2 - eSh >= max e1 e2` and exact recovery `(e1 + e2 - eSh) + eSh = e1 + e2`

- **Original Paper:** Yuxiang Wei, Sherry Ruan, Liwei Jiang, Qizhen Lan, Jonas Mueller, [arXiv:2612.05742](https://arxiv.org/abs/2612.05742)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a99725c01ca44298`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_llm_peer_echo.py`](src/verify_llm_peer_echo.py), [`lean/LlmPeerEcho.lean`](lean/LlmPeerEcho.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuxiang Wei, Sherry Ruan, Liwei Jiang, Qizhen Lan, Jonas Mueller ([arXiv:2612.05742](https://arxiv.org/abs/2612.05742), *Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages*) study Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages.

## Our Verified Contribution

1. **Universal Shared-Error Overlap Conservation proving two review stages with errors `e1, e2` sharing `eSh <= min e1 e2` echo errors satisfy unique-error count `e1 + e2 - eSh >= max e1 e2` and exact recovery `(e1 + e2 - eSh) + eSh = e1 + e2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM Peer-Review Shared-Error Inclusion-Exclusion Conservation) (Python `0/0/0`, `a99725c01ca44298`):** exact-Q/integer verification.
