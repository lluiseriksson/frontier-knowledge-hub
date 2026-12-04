# CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users: Constructive Lean 4 Universal Non-Overlapping User-Pool Conservation proving that disjoint source-domain users `nA` and target-domain users `nB` (`nA + nB = nTot`) satisfy `nA <= nTot ∧ nTot - nA = nB`

- **Original Paper:** Hyeongjun Yun, Taesan Kim, Dongjoon Hong, Junui Hong, Jihoon Oh, Kijung Park, MinCheol Cho, Kihyuk Song, Jaegul Choo, Chung Park, [arXiv:2612.04785](https://arxiv.org/abs/2612.04785)
- **Date (UTC):** 2026-12-04T18:59:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee30d899ea44c003`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cure_crossdom_rl.py`](src/verify_cure_crossdom_rl.py), [`lean/CureCrossdomRl.lean`](lean/CureCrossdomRl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hyeongjun Yun, Taesan Kim, Dongjoon Hong, Junui Hong, Jihoon Oh, Kijung Park, MinCheol Cho, Kihyuk Song, Jaegul Choo, Chung Park ([arXiv:2612.04785](https://arxiv.org/abs/2612.04785), *CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users*) study CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users.

## Our Verified Contribution

1. **Universal Non-Overlapping User-Pool Conservation proving that disjoint source-domain users `nA` and target-domain users `nB` (`nA + nB = nTot`) satisfy `nA <= nTot ∧ nTot - nA = nB` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CURE Non-Overlapping Cross-Domain User-Population Conservation) (Python `0/0/0`, `ee30d899ea44c003`):** exact-Q/integer verification.
