# Sweep #5648 — SageVLA-A2: Zero-Shot Instruction Following with Unified Autoregressive Reasoning: Constructive Lean 4 Universal Unified-Context Window Safety proving instruction (`nInst`), autoregressive reasoning (`nReas`), and action (`nAct`) token counts within `nInst + nReas + nAct <= ctx` preserve exact remaining context slack `ctx - (nInst + nReas + nAct)` (`arXiv:2612.06090`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Haoxiang Ma, Jiahao Jiang, Liqun He, Xiaoxu Xu, Yuxiang Zhou, Ziyan He, Jiafei Cao, Jiaqi Peng, Hangxu Liu, Guosheng Li, Zhaxizhuoma, Hongtao Zhang, Yili Tang, Yunsong Zhou, Yang Tian, Junhao Cai, Yangkun Zhu, Yuan Gao, Xing Gao, Dongzhan Zhou, Ming Zhou, Chunhua Shen, Yao Mu, Weinan Zhang ([arXiv:2612.06090](https://arxiv.org/abs/2612.06090))
- **Contribution:** `contributions/2026-12-04_sagevla-a2-zs-lean` (#5484)
- **Verification:** Python `0/0/0` (`5fa11b8f8b94d19f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Unified-Context Window Safety proving instruction (`nInst`), autoregressive reasoning (`nReas`), and action (`nAct`) token counts within `nInst + nReas + nAct <= ctx` preserve exact remaining context slack `ctx - (nInst + nReas + nAct)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SageVLA-A2 Unified Autoregressive Instruction-Reasoning-Action Context Bound) (`0/0/0`):** exact arithmetic audit (`5fa11b8f8b94d19f`).
