# Sweep #4209 — Visual In-Context Reinforcement Learning with General-Purpose Pretrained Regressors: Constructive Lean 4 Universal in-context trajectory growth proving adding one demonstration episode of horizon `H` to `K` prior episodes increases regressor context steps by exact `H` (`(K + 1) * H = K * H + H`) (`arXiv:2612.01153`)

- **Date (UTC):** 2026-12-04T09:45:38Z
- **Original author(s):** Heng-Zhuang Li, Zhen Xu, Hao-Run Cai, Si-Yang Liu, Jun-Peng Jiang, Han-Jia Ye ([arXiv:2612.01153](https://arxiv.org/abs/2612.01153))
- **Contribution:** `contributions/2026-12-04_vicrl-reg-context-lean` (#4109)
- **Verification:** Python `0/0/0` (`b03ec6e39b9ea0ed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal in-context trajectory growth proving adding one demonstration episode of horizon `H` to `K` prior episodes increases regressor context steps by exact `H` (`(K + 1) * H = K * H + H`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Visual In-Context RL Pretrained-Regressor Context Scaling Identity) (`0/0/0`):** exact arithmetic audit (`b03ec6e39b9ea0ed`).
