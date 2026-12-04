# Continual Imitation Learning in World Action Models: Understanding Forgetting Across Modules: Constructive Lean 4 Universal Modular-Forgetting Contraction proving that freezing or regularizing the world-model module (`fWm' <= fWm`) while holding encoder `fVis` and action-head `fAct` forgetting fixed monotonically reduces total WAM forgetting `fVis + fWm' + fAct <= fVis + fWm + fAct`

- **Original Paper:** Tianqi Wang, Yang Chen, Jie Zhang, Li Shen, Dongjie Wang, Chuan Guo, Jingcai Guo, [arXiv:2612.04886](https://arxiv.org/abs/2612.04886)
- **Date (UTC):** 2026-12-04T18:59:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ea24c3220bfd2c0e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cil_wam_forget.py`](src/verify_cil_wam_forget.py), [`lean/CilWamForget.lean`](lean/CilWamForget.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tianqi Wang, Yang Chen, Jie Zhang, Li Shen, Dongjie Wang, Chuan Guo, Jingcai Guo ([arXiv:2612.04886](https://arxiv.org/abs/2612.04886), *Continual Imitation Learning in World Action Models: Understanding Forgetting Across Modules*) study Continual Imitation Learning in World Action Models: Understanding Forgetting Across Modules.

## Our Verified Contribution

1. **Universal Modular-Forgetting Contraction proving that freezing or regularizing the world-model module (`fWm' <= fWm`) while holding encoder `fVis` and action-head `fAct` forgetting fixed monotonically reduces total WAM forgetting `fVis + fWm' + fAct <= fVis + fWm + fAct` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Continual Imitation Learning World-Action-Model Modular Forgetting Bound) (Python `0/0/0`, `ea24c3220bfd2c0e`):** exact-Q/integer verification.
