# Sweep #4966 — SimWorld as Policy: Reconstructed Worlds for Execution-Time Action Evaluation: Constructive Lean 4 Universal Rollout-Selection Dominance proving choosing the best of three simulated action-rollout scores `Nat.max (Nat.max v1 v2) v3` dominates every individual candidate `v1 <= best ∧ v2 <= best ∧ v3 <= best` (`arXiv:2612.04911`)

- **Date (UTC):** 2026-12-04T18:59:34Z
- **Original author(s):** Libo Long, Rui Hu, Dejie Yang, Xibo Ding, Youyin Wang, Changxin He, Hongyi Yang, Chenhao Wang, Jianhua Xu, Rui Hui, Lin Ma, Chao Yang ([arXiv:2612.04911](https://arxiv.org/abs/2612.04911))
- **Contribution:** `contributions/2026-12-04_simworld-policy-lean` (#4820)
- **Verification:** Python `0/0/0` (`8e90feab7a48df8b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Rollout-Selection Dominance proving choosing the best of three simulated action-rollout scores `Nat.max (Nat.max v1 v2) v3` dominates every individual candidate `v1 <= best ∧ v2 <= best ∧ v3 <= best` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SimWorld Execution-Time Candidate-Action Argmax Dominance Bound) (`0/0/0`):** exact arithmetic audit (`8e90feab7a48df8b`).
