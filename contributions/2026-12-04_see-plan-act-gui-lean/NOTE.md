# See, Plan, Act: Aligning Task Progress and Action Execution in GUI Reinforcement Learning: Constructive Lean 4 Universal GUI Task-Progress Descent proving any valid step advancing completed milestones by `1` (`done + rem = tot`, `1 <= rem`) preserves total milestone count `(done + 1) + (rem - 1) = tot` while strictly decreasing remaining steps

- **Original Paper:** Run Liu, Jiaxin Guo, Zhongwang Lun, Haosen Dong, Xuyi Yang, Chenxu Zhang, KaiKai Wang, Chen Yao, Xiaobin Hu, [arXiv:2612.05569](https://arxiv.org/abs/2612.05569)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9bc23593b948ecc3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_see_plan_act_gui.py`](src/verify_see_plan_act_gui.py), [`lean/SeePlanActGui.lean`](lean/SeePlanActGui.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Run Liu, Jiaxin Guo, Zhongwang Lun, Haosen Dong, Xuyi Yang, Chenxu Zhang, KaiKai Wang, Chen Yao, Xiaobin Hu ([arXiv:2612.05569](https://arxiv.org/abs/2612.05569), *See, Plan, Act: Aligning Task Progress and Action Execution in GUI Reinforcement Learning*) study See, Plan, Act: Aligning Task Progress and Action Execution in GUI Reinforcement Learning.

## Our Verified Contribution

1. **Universal GUI Task-Progress Descent proving any valid step advancing completed milestones by `1` (`done + rem = tot`, `1 <= rem`) preserves total milestone count `(done + 1) + (rem - 1) = tot` while strictly decreasing remaining steps (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (See-Plan-Act GUI RL Milestone Progress Conservation) (Python `0/0/0`, `9bc23593b948ecc3`):** exact-Q/integer verification.
