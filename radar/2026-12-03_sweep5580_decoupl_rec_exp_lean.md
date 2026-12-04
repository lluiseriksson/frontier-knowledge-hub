# Sweep #5580 — The Price of Decoupling Recommendation and Exploration in Hybrid Policy Identification: Constructive Lean 4 Universal Decoupled-Budget Conservation proving reallocating `1 <= d <= bRec` samples from recommendation to exploration strictly raises exploration coverage `bExp < bExp + d` while conserving total sample budget `(bExp + d) + (bRec - d) = bExp + bRec` (`arXiv:2612.05912`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Kaixiang Wang, Zhaojiacheng Zhou, Junjie Li, Jiong Lou, Jie Li ([arXiv:2612.05912](https://arxiv.org/abs/2612.05912))
- **Contribution:** `contributions/2026-12-04_decoupl-rec-exp-lean` (#5416)
- **Verification:** Python `0/0/0` (`d5b425b5615661c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Decoupled-Budget Conservation proving reallocating `1 <= d <= bRec` samples from recommendation to exploration strictly raises exploration coverage `bExp < bExp + d` while conserving total sample budget `(bExp + d) + (bRec - d) = bExp + bRec` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Decoupled Exploration-Recommendation Hybrid Policy Budget Tradeoff) (`0/0/0`):** exact arithmetic audit (`d5b425b5615661c4`).
