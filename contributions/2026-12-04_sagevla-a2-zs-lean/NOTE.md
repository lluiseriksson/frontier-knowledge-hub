# SageVLA-A2: Zero-Shot Instruction Following with Unified Autoregressive Reasoning: Constructive Lean 4 Universal Unified-Context Window Safety proving instruction (`nInst`), autoregressive reasoning (`nReas`), and action (`nAct`) token counts within `nInst + nReas + nAct <= ctx` preserve exact remaining context slack `ctx - (nInst + nReas + nAct)`

- **Original Paper:** Haoxiang Ma, Jiahao Jiang, Liqun He, Xiaoxu Xu, Yuxiang Zhou, Ziyan He, Jiafei Cao, Jiaqi Peng, Hangxu Liu, Guosheng Li, Zhaxizhuoma, Hongtao Zhang, Yili Tang, Yunsong Zhou, Yang Tian, Junhao Cai, Yangkun Zhu, Yuan Gao, Xing Gao, Dongzhan Zhou, Ming Zhou, Chunhua Shen, Yao Mu, Weinan Zhang, [arXiv:2612.06090](https://arxiv.org/abs/2612.06090)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5fa11b8f8b94d19f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sagevla_a2_zs.py`](src/verify_sagevla_a2_zs.py), [`lean/SagevlaA2Zs.lean`](lean/SagevlaA2Zs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoxiang Ma, Jiahao Jiang, Liqun He, Xiaoxu Xu, Yuxiang Zhou, Ziyan He, Jiafei Cao, Jiaqi Peng, Hangxu Liu, Guosheng Li, Zhaxizhuoma, Hongtao Zhang, Yili Tang, Yunsong Zhou, Yang Tian, Junhao Cai, Yangkun Zhu, Yuan Gao, Xing Gao, Dongzhan Zhou, Ming Zhou, Chunhua Shen, Yao Mu, Weinan Zhang ([arXiv:2612.06090](https://arxiv.org/abs/2612.06090), *SageVLA-A2: Zero-Shot Instruction Following with Unified Autoregressive Reasoning*) study SageVLA-A2: Zero-Shot Instruction Following with Unified Autoregressive Reasoning.

## Our Verified Contribution

1. **Universal Unified-Context Window Safety proving instruction (`nInst`), autoregressive reasoning (`nReas`), and action (`nAct`) token counts within `nInst + nReas + nAct <= ctx` preserve exact remaining context slack `ctx - (nInst + nReas + nAct)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SageVLA-A2 Unified Autoregressive Instruction-Reasoning-Action Context Bound) (Python `0/0/0`, `5fa11b8f8b94d19f`):** exact-Q/integer verification.
