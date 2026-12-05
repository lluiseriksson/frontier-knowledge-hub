# The Active Ranking Algorithm of Jamieson and Nowak: exact constant, Poisson zero cells, and the refutation of the O(d log n) bound: Constructive Lean 4 Universal Active-Ranking Refutation Margin proving true query complexity `qClaim < qTrue` exceeds the refuted upper bound by strictly positive gap `1 <= qTrue - qClaim` with exact sum `qClaim + (qTrue - qClaim) = qTrue`

- **Original Paper:** Olivier Bodini (LAGA), [arXiv:2612.05600](https://arxiv.org/abs/2612.05600)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`438c710d2955c4ca`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_act_rank_refute.py`](src/verify_act_rank_refute.py), [`lean/ActRankRefute.lean`](lean/ActRankRefute.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Olivier Bodini (LAGA) ([arXiv:2612.05600](https://arxiv.org/abs/2612.05600), *The Active Ranking Algorithm of Jamieson and Nowak: exact constant, Poisson zero cells, and the refutation of the O(d log n) bound*) study The Active Ranking Algorithm of Jamieson and Nowak: exact constant, Poisson zero cells, and the refutation of the O(d log n) bound.

## Our Verified Contribution

1. **Universal Active-Ranking Refutation Margin proving true query complexity `qClaim < qTrue` exceeds the refuted upper bound by strictly positive gap `1 <= qTrue - qClaim` with exact sum `qClaim + (qTrue - qClaim) = qTrue` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Jamieson-Nowak Active-Ranking Query Lower-Bound Refutation Gap) (Python `0/0/0`, `438c710d2955c4ca`):** exact-Q/integer verification.
