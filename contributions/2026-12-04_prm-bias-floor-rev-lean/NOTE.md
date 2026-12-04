# The Price of Imperfect Process Rewards: Bias Floors and Finite-Budget Reversals: Constructive Lean 4 Universal PRM-reversal witness proving whenever a suboptimal policy's upward process-reward bias exceeds the true value gap (`rGood - rBad < b` with `rBad < rGood`), the biased PRM strictly reverses policy preference (`rGood < rBad + b`)

- **Original Paper:** Yunhe Li, Yuke Wang, Mengzhe Ruan, Hao Shi, Congliang Chen, Linqi Song, [arXiv:2612.01277](https://arxiv.org/abs/2612.01277)
- **Date (UTC):** 2026-12-04T09:45:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6e7ea0e7ce53dde8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_prm_bias_floor_rev.py`](src/verify_prm_bias_floor_rev.py), [`lean/PrmBiasFloorRev.lean`](lean/PrmBiasFloorRev.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yunhe Li, Yuke Wang, Mengzhe Ruan, Hao Shi, Congliang Chen, Linqi Song ([arXiv:2612.01277](https://arxiv.org/abs/2612.01277), *The Price of Imperfect Process Rewards: Bias Floors and Finite-Budget Reversals*) study The Price of Imperfect Process Rewards: Bias Floors and Finite-Budget Reversals.

## Our Verified Contribution

1. **Universal PRM-reversal witness proving whenever a suboptimal policy's upward process-reward bias exceeds the true value gap (`rGood - rBad < b` with `rBad < rGood`), the biased PRM strictly reverses policy preference (`rGood < rBad + b`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Imperfect Process-Reward Model Finite-Budget Ranking-Reversal Criterion) (Python `0/0/0`, `6e7ea0e7ce53dde8`):** exact-Q/integer verification.
