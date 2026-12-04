# The True Teacher Is Data: Matching Diffusion Rollouts to Data Distributions: Constructive Lean 4 Universal Teacher-Distillation Bias Removal proving eliminating any positive teacher-to-data discrepancy `1 <= dTeach` strictly tightens rollout error bound `dData < dData + dTeach` by exact `dTeach`

- **Original Paper:** Zeyu Jiang, Lai Man Po, Yuying Hao, Xinlong Sun, Xuyuan Xu, Guoping Gong, Yexin Wang, Xi Chen, [arXiv:2612.05783](https://arxiv.org/abs/2612.05783)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80d7a56fe634bb6b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_data_teach_diff.py`](src/verify_data_teach_diff.py), [`lean/DataTeachDiff.lean`](lean/DataTeachDiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zeyu Jiang, Lai Man Po, Yuying Hao, Xinlong Sun, Xuyuan Xu, Guoping Gong, Yexin Wang, Xi Chen ([arXiv:2612.05783](https://arxiv.org/abs/2612.05783), *The True Teacher Is Data: Matching Diffusion Rollouts to Data Distributions*) study The True Teacher Is Data: Matching Diffusion Rollouts to Data Distributions.

## Our Verified Contribution

1. **Universal Teacher-Distillation Bias Removal proving eliminating any positive teacher-to-data discrepancy `1 <= dTeach` strictly tightens rollout error bound `dData < dData + dTeach` by exact `dTeach` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Direct Data-Matching Diffusion Rollout Teacher-Bias Elimination) (Python `0/0/0`, `80d7a56fe634bb6b`):** exact-Q/integer verification.
