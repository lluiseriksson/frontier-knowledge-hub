# SimWorld as Policy: Reconstructed Worlds for Execution-Time Action Evaluation: Constructive Lean 4 Universal Rollout-Selection Dominance proving choosing the best of three simulated action-rollout scores `Nat.max (Nat.max v1 v2) v3` dominates every individual candidate `v1 <= best ∧ v2 <= best ∧ v3 <= best`

- **Original Paper:** Libo Long, Rui Hu, Dejie Yang, Xibo Ding, Youyin Wang, Changxin He, Hongyi Yang, Chenhao Wang, Jianhua Xu, Rui Hui, Lin Ma, Chao Yang, [arXiv:2612.04911](https://arxiv.org/abs/2612.04911)
- **Date (UTC):** 2026-12-04T18:59:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8e90feab7a48df8b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_simworld_policy.py`](src/verify_simworld_policy.py), [`lean/SimworldPolicy.lean`](lean/SimworldPolicy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Libo Long, Rui Hu, Dejie Yang, Xibo Ding, Youyin Wang, Changxin He, Hongyi Yang, Chenhao Wang, Jianhua Xu, Rui Hui, Lin Ma, Chao Yang ([arXiv:2612.04911](https://arxiv.org/abs/2612.04911), *SimWorld as Policy: Reconstructed Worlds for Execution-Time Action Evaluation*) study SimWorld as Policy: Reconstructed Worlds for Execution-Time Action Evaluation.

## Our Verified Contribution

1. **Universal Rollout-Selection Dominance proving choosing the best of three simulated action-rollout scores `Nat.max (Nat.max v1 v2) v3` dominates every individual candidate `v1 <= best ∧ v2 <= best ∧ v3 <= best` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SimWorld Execution-Time Candidate-Action Argmax Dominance Bound) (Python `0/0/0`, `8e90feab7a48df8b`):** exact-Q/integer verification.
