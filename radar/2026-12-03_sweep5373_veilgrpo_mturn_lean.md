# Sweep #5373 — VeilGRPO: Observation-Masked GRPO for Robust Multi-Turn LLM Agents: Constructive Lean 4 Universal Observation-Masking Conservation proving masking `tObs >= 1` environment-observation tokens out of `tTot = tAct + tObs` multi-turn tokens strictly focuses GRPO policy-gradient updates onto agent-action tokens `tAct < tTot ∧ tTot - tAct = tObs` (`arXiv:2612.05497`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Jianwei Sun, Jiaxuan Xie, Shichen Yang, Wenhui Luo, Yifeng He, Xuan Ji, Blaze Zhang, Alex Wei ([arXiv:2612.05497](https://arxiv.org/abs/2612.05497))
- **Contribution:** `contributions/2026-12-04_veilgrpo-mturn-lean` (#5209)
- **Verification:** Python `0/0/0` (`3c7265d637740343`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Observation-Masking Conservation proving masking `tObs >= 1` environment-observation tokens out of `tTot = tAct + tObs` multi-turn tokens strictly focuses GRPO policy-gradient updates onto agent-action tokens `tAct < tTot ∧ tTot - tAct = tObs` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (VeilGRPO Observation-Masked Multi-Turn Policy-Gradient Token Conservation) (`0/0/0`):** exact arithmetic audit (`3c7265d637740343`).
