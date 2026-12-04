# Visual In-Context Reinforcement Learning with General-Purpose Pretrained Regressors: Constructive Lean 4 Universal in-context trajectory growth proving adding one demonstration episode of horizon `H` to `K` prior episodes increases regressor context steps by exact `H` (`(K + 1) * H = K * H + H`)

- **Original Paper:** Heng-Zhuang Li, Zhen Xu, Hao-Run Cai, Si-Yang Liu, Jun-Peng Jiang, Han-Jia Ye, [arXiv:2612.01153](https://arxiv.org/abs/2612.01153)
- **Date (UTC):** 2026-12-04T09:45:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b03ec6e39b9ea0ed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vicrl_reg_context.py`](src/verify_vicrl_reg_context.py), [`lean/VicrlRegContext.lean`](lean/VicrlRegContext.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Heng-Zhuang Li, Zhen Xu, Hao-Run Cai, Si-Yang Liu, Jun-Peng Jiang, Han-Jia Ye ([arXiv:2612.01153](https://arxiv.org/abs/2612.01153), *Visual In-Context Reinforcement Learning with General-Purpose Pretrained Regressors*) study Visual In-Context Reinforcement Learning with General-Purpose Pretrained Regressors.

## Our Verified Contribution

1. **Universal in-context trajectory growth proving adding one demonstration episode of horizon `H` to `K` prior episodes increases regressor context steps by exact `H` (`(K + 1) * H = K * H + H`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Visual In-Context RL Pretrained-Regressor Context Scaling Identity) (Python `0/0/0`, `b03ec6e39b9ea0ed`):** exact-Q/integer verification.
