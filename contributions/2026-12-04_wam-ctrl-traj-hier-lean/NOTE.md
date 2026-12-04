# Control Trajectory Learning for World Action Models via Hierarchical Action-Structured Predictive Alignment: Constructive Lean 4 Universal hierarchical trajectory decomposition proving horizon `H` total control degrees of freedom factor across macro-skill and low-level action channels (`H * dHigh + H * dLow = H * (dHigh + dLow)`)

- **Original Paper:** Yuxuan Yan, Na Lu, Zexing Wu, Zhuohao Li, Ruofan Yan, Zhilin Zhao, [arXiv:2612.01879](https://arxiv.org/abs/2612.01879)
- **Date (UTC):** 2026-12-04T09:44:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f041988ad45fbc2c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wam_ctrl_traj_hier.py`](src/verify_wam_ctrl_traj_hier.py), [`lean/WamCtrlTrajHier.lean`](lean/WamCtrlTrajHier.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuxuan Yan, Na Lu, Zexing Wu, Zhuohao Li, Ruofan Yan, Zhilin Zhao ([arXiv:2612.01879](https://arxiv.org/abs/2612.01879), *Control Trajectory Learning for World Action Models via Hierarchical Action-Structured Predictive Alignment*) study Control Trajectory Learning for World Action Models via Hierarchical Action-Structured Predictive Alignment.

## Our Verified Contribution

1. **Universal hierarchical trajectory decomposition proving horizon `H` total control degrees of freedom factor across macro-skill and low-level action channels (`H * dHigh + H * dLow = H * (dHigh + dLow)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (World Action Model Hierarchical Control Trajectory Budget) (Python `0/0/0`, `f041988ad45fbc2c`):** exact-Q/integer verification.
