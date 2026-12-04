# JPT-Pruner: Joint Patch-Token Pruning for Vision-Language-Action Models: Constructive Lean 4 Universal Joint-Pruning Quadratic Savings proving pruning `nPrune >= 1` visual-patch and language tokens (`nKeep + nPrune = nFull`) strictly lowers quadratic self-attention cost `nKeep * nKeep < nFull * nFull`

- **Original Paper:** Zhengxin Li, Chongzhen Tian, Hui Yuan, Longyue Qian, Tao Zhou, Jinglin Zhang, [arXiv:2612.05108](https://arxiv.org/abs/2612.05108)
- **Date (UTC):** 2026-12-04T19:00:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c7c45831d077c36`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jpt_pruner_vla.py`](src/verify_jpt_pruner_vla.py), [`lean/JptPrunerVla.lean`](lean/JptPrunerVla.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhengxin Li, Chongzhen Tian, Hui Yuan, Longyue Qian, Tao Zhou, Jinglin Zhang ([arXiv:2612.05108](https://arxiv.org/abs/2612.05108), *JPT-Pruner: Joint Patch-Token Pruning for Vision-Language-Action Models*) study JPT-Pruner: Joint Patch-Token Pruning for Vision-Language-Action Models.

## Our Verified Contribution

1. **Universal Joint-Pruning Quadratic Savings proving pruning `nPrune >= 1` visual-patch and language tokens (`nKeep + nPrune = nFull`) strictly lowers quadratic self-attention cost `nKeep * nKeep < nFull * nFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (JPT-Pruner Joint Patch-Token Pruning Quadratic Attention-Savings Bound) (Python `0/0/0`, `4c7c45831d077c36`):** exact-Q/integer verification.
