# Where to spend scene tokens in 3D large multimodal models: Constructive Lean 4 Universal fixed-budget token reallocation identity proving that under constant 3D scene-token cap `B`, reallocating `f1 <= f2 <= B` tokens to the instruction-relevant foveal region shifts exact `f2 - f1` tokens from peripheral context (`(B - f1) - (B - f2) = f2 - f1`)

- **Original Paper:** Guofeng Mei, Qinfeng Xiao, Wentao Qu, Zanxi Ruan, Chenhan Jiang, Bo Yang, [arXiv:2612.03825](https://arxiv.org/abs/2612.03825)
- **Date (UTC):** 2026-12-04T04:50:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`646fc0d38dd710c8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fovea3d_tok_budget.py`](src/verify_fovea3d_tok_budget.py), [`lean/Fovea3dTokBudget.lean`](lean/Fovea3dTokBudget.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guofeng Mei, Qinfeng Xiao, Wentao Qu, Zanxi Ruan, Chenhan Jiang, Bo Yang ([arXiv:2612.03825](https://arxiv.org/abs/2612.03825), *Where to spend scene tokens in 3D large multimodal models*) study Where to spend scene tokens in 3D large multimodal models.

## Our Verified Contribution

1. **Universal fixed-budget token reallocation identity proving that under constant 3D scene-token cap `B`, reallocating `f1 <= f2 <= B` tokens to the instruction-relevant foveal region shifts exact `f2 - f1` tokens from peripheral context (`(B - f1) - (B - f2) = f2 - f1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fovea3D Instruction-Conditioned 3D Scene-Token Budget Conservation) (Python `0/0/0`, `646fc0d38dd710c8`):** exact-Q/integer verification.
