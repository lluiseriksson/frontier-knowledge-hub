# Efficient U-Statistics with Instrumental Variables (Probabilistic Index & Win Ratio): Constructive Lean 4 Universal Mann--Whitney Probabilistic-Index [0, 1] Enclosure & Complement Symmetry + Zero-Axiom [] 16-Pair Kernel

- **Original Paper:** Shuyuan Chen, Yifan Cui, [arXiv:2612.01415](https://arxiv.org/abs/2612.01415)
- **Date (UTC):** 2026-12-03T17:02:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f511081fc1c0fbe1`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_iv_ustat_win_ratio.py`](src/verify_iv_ustat_win_ratio.py), [`lean/IvUstatWinRatio.lean`](lean/IvUstatWinRatio.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuyuan Chen and Yifan Cui ([arXiv:2612.01415](https://arxiv.org/abs/2612.01415), *Efficient learning using U-statistics with a valid instrumental variable*) derive semiparametric efficient influence functions for U-statistic rank estimands (probabilistic index and win ratio) under hidden confounding with an instrumental variable.

## Our Verified Contribution

1. **Universal Mann--Whitney Probabilistic-Index `[0, 1]` Enclosure & Complement Symmetry (`w + l + t = N -> 0 <= 2w + t <= 2N ∧ (2w + t) + (2l + t) = 2N`) & Zero-Axiom `[]` 16-Pair Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact probability enclosure and win-loss duality.
2. **Exact-Q 16-Pair U-Statistic Win-Ratio Audit (`PI = 11/16, WR = 5/2`, Python `0/0/0`):** checks exact partition and win ratio.
