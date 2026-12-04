# How Should Robots Act? Evaluating Preference-Aligned Mobile Manipulation: Constructive Lean 4 Universal pairwise-preference accounting proving wins, ties, and losses (`nWin + nTie + nLoss = nPairs`) with `nLoss < nWin` guarantee positive net preference advantage (`1 <= nWin - nLoss`) and valid bounds (`nWin <= nPairs`)

- **Original Paper:** Xinshuai Song, Erqi Fang, Qianran Sun, Han Huang, Jianheng Ye, Tao Pu, [arXiv:2612.02116](https://arxiv.org/abs/2612.02116)
- **Date (UTC):** 2026-12-04T09:44:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7ec4019925c81973`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pref_align_mobman.py`](src/verify_pref_align_mobman.py), [`lean/PrefAlignMobman.lean`](lean/PrefAlignMobman.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinshuai Song, Erqi Fang, Qianran Sun, Han Huang, Jianheng Ye, Tao Pu ([arXiv:2612.02116](https://arxiv.org/abs/2612.02116), *How Should Robots Act? Evaluating Preference-Aligned Mobile Manipulation*) study How Should Robots Act? Evaluating Preference-Aligned Mobile Manipulation.

## Our Verified Contribution

1. **Universal pairwise-preference accounting proving wins, ties, and losses (`nWin + nTie + nLoss = nPairs`) with `nLoss < nWin` guarantee positive net preference advantage (`1 <= nWin - nLoss`) and valid bounds (`nWin <= nPairs`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Preference-Aligned Mobile-Manipulation Pairwise Win-Tie-Loss Conservation) (Python `0/0/0`, `7ec4019925c81973`):** exact-Q/integer verification.
