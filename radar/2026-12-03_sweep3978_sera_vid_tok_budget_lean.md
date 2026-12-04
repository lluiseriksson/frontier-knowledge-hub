# Sweep #3978 — SERA: Coupling Representative Selection and Budget Allocation for Video Token Compression: Constructive Lean 4 Universal token-budget allocation law proving shifting `d <= bAux` tokens from auxiliary frames to representative keyframes preserves the total video token budget `B` (`(bRep + d) + (bAux - d) = bRep + bAux`) (`arXiv:2612.01812`)

- **Date (UTC):** 2026-12-04T09:44:48Z
- **Original author(s):** Yangjian Chen, Yiting Wang, Libin Ma, Baokun Pan, Xing Gao ([arXiv:2612.01812](https://arxiv.org/abs/2612.01812))
- **Contribution:** `contributions/2026-12-04_sera-vid-tok-budget-lean` (#3878)
- **Verification:** Python `0/0/0` (`106344684c2b6539`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal token-budget allocation law proving shifting `d <= bAux` tokens from auxiliary frames to representative keyframes preserves the total video token budget `B` (`(bRep + d) + (bAux - d) = bRep + bAux`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SERA Video-Token Compression Budget Conservation) (`0/0/0`):** exact arithmetic audit (`106344684c2b6539`).
