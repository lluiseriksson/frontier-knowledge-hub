# ECR-LoRA: Evolving Core LoRA and Complementary Residual LoRAs for Class-Incremental Learning: Constructive Lean 4 Universal PECL rank-decomposition theorem proving pairing an evolving shared core LoRA (`rCore`) with a complementary task-specific residual LoRA (`1 <= rRes`) strictly expands per-task subspace capacity (`rCore < rCore + rRes`)

- **Original Paper:** Yijian Fan, De Cheng, Yuzhou Cao, Xiaojun Chang, [arXiv:2612.02986](https://arxiv.org/abs/2612.02986)
- **Date (UTC):** 2026-12-04T04:51:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3e871d6167cb6066`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ecrlora_pecl.py`](src/verify_ecrlora_pecl.py), [`lean/EcrloraPecl.lean`](lean/EcrloraPecl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yijian Fan, De Cheng, Yuzhou Cao, Xiaojun Chang ([arXiv:2612.02986](https://arxiv.org/abs/2612.02986), *ECR-LoRA: Evolving Core LoRA and Complementary Residual LoRAs for Class-Incremental Learning*) study ECR-LoRA: Evolving Core LoRA and Complementary Residual LoRAs for Class-Incremental Learning.

## Our Verified Contribution

1. **Universal PECL rank-decomposition theorem proving pairing an evolving shared core LoRA (`rCore`) with a complementary task-specific residual LoRA (`1 <= rRes`) strictly expands per-task subspace capacity (`rCore < rCore + rRes`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ECR-LoRA Core-Plus-Residual Adaptation Rank Expansion Bound) (Python `0/0/0`, `3e871d6167cb6066`):** exact-Q/integer verification.
