# From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making: Constructive Lean 4 Universal task-progress completion equivalence proving that for `d <= T` completed embodied subgoals, zero remaining work (`T - d = 0`) holds IFF full task completion (`d = T`) is achieved

- **Original Paper:** Peng-zhe Mao, Yu-Wei Zhan, Qihe Pan, Xiao-Qian Liu, Zhen-Duo Chen, Xin Luo, [arXiv:2612.03548](https://arxiv.org/abs/2612.03548)
- **Date (UTC):** 2026-12-04T04:50:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c60c78bf4695ec4c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_task_state_wm_pr.py`](src/verify_task_state_wm_pr.py), [`lean/TaskStateWmPr.lean`](lean/TaskStateWmPr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peng-zhe Mao, Yu-Wei Zhan, Qihe Pan, Xiao-Qian Liu, Zhen-Duo Chen, Xin Luo ([arXiv:2612.03548](https://arxiv.org/abs/2612.03548), *From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making*) study From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making.

## Our Verified Contribution

1. **Universal task-progress completion equivalence proving that for `d <= T` completed embodied subgoals, zero remaining work (`T - d = 0`) holds IFF full task completion (`d = T`) is achieved (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Task-State World Model Embodied Subgoal Completion Equivalence) (Python `0/0/0`, `c60c78bf4695ec4c`):** exact-Q/integer verification.
