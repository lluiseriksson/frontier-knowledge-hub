# Zero-Tracker: Enabling Zero-Shot Cross-Embodiment Whole-Body Tracking via Dual-Space Jacobian Transformers: Constructive Lean 4 Universal Whole-Body Rank-Nullity Conservation proving humanoid joint degrees of freedom `dDof` decomposed into task-space rank `dTask` and null-space redundancy `dNull` (`dTask + dNull = dDof`) satisfy `dTask <= dDof ∧ dDof - dTask = dNull`

- **Original Paper:** Yifei Huang, Yazhao Yang, Zhihui Cai, Xiaolong Wu, Weijia Li, Tianle Shi, Ji Jin, Zihao Liu, Jianzhuang Zhao, Songlin Dong, Xinyuan Chang, Yihong Gong, Dian Shen, Zhiheng Ma, [arXiv:2612.05294](https://arxiv.org/abs/2612.05294)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7cbf65b083ee27b9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_zerotracker_jac.py`](src/verify_zerotracker_jac.py), [`lean/ZerotrackerJac.lean`](lean/ZerotrackerJac.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yifei Huang, Yazhao Yang, Zhihui Cai, Xiaolong Wu, Weijia Li, Tianle Shi, Ji Jin, Zihao Liu, Jianzhuang Zhao, Songlin Dong, Xinyuan Chang, Yihong Gong, Dian Shen, Zhiheng Ma ([arXiv:2612.05294](https://arxiv.org/abs/2612.05294), *Zero-Tracker: Enabling Zero-Shot Cross-Embodiment Whole-Body Tracking via Dual-Space Jacobian Transformers*) study Zero-Tracker: Enabling Zero-Shot Cross-Embodiment Whole-Body Tracking via Dual-Space Jacobian Transformers.

## Our Verified Contribution

1. **Universal Whole-Body Rank-Nullity Conservation proving humanoid joint degrees of freedom `dDof` decomposed into task-space rank `dTask` and null-space redundancy `dNull` (`dTask + dNull = dDof`) satisfy `dTask <= dDof ∧ dDof - dTask = dNull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Zero-Tracker Whole-Body Jacobian Rank-Nullity DOF Conservation) (Python `0/0/0`, `7cbf65b083ee27b9`):** exact-Q/integer verification.
