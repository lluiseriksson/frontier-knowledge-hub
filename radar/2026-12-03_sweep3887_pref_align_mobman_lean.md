# Sweep #3887 — How Should Robots Act? Evaluating Preference-Aligned Mobile Manipulation: Constructive Lean 4 Universal pairwise-preference accounting proving wins, ties, and losses (`nWin + nTie + nLoss = nPairs`) with `nLoss < nWin` guarantee positive net preference advantage (`1 <= nWin - nLoss`) and valid bounds (`nWin <= nPairs`) (`arXiv:2612.02116`)

- **Date (UTC):** 2026-12-04T09:44:26Z
- **Original author(s):** Xinshuai Song, Erqi Fang, Qianran Sun, Han Huang, Jianheng Ye, Tao Pu ([arXiv:2612.02116](https://arxiv.org/abs/2612.02116))
- **Contribution:** `contributions/2026-12-04_pref-align-mobman-lean` (#3787)
- **Verification:** Python `0/0/0` (`7ec4019925c81973`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal pairwise-preference accounting proving wins, ties, and losses (`nWin + nTie + nLoss = nPairs`) with `nLoss < nWin` guarantee positive net preference advantage (`1 <= nWin - nLoss`) and valid bounds (`nWin <= nPairs`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Preference-Aligned Mobile-Manipulation Pairwise Win-Tie-Loss Conservation) (`0/0/0`):** exact arithmetic audit (`7ec4019925c81973`).
