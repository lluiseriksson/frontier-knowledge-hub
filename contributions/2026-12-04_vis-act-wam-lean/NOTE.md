# Beyond Joint Generation: Learning Visual--Action Consistency in World Action Models for Cross-Embodiment Navigation: Constructive Lean 4 Universal Joint Visual-Action Consistency Margin proving bounded visual rollout drift `eVis <= bVis` and action-consistency residual `eAct <= bAct` bound total navigation mismatch `eVis + eAct <= bVis + bAct` with additive slack conservation

- **Original Paper:** Yingnan Guo, Jintao Kong, Zedong Chu, Minghua Luo, Zhicheng Liu, Yanfen Shen, Weihuang Chen, Yu Zhang, Xiaolong Wu, Mu Xu, [arXiv:2612.05977](https://arxiv.org/abs/2612.05977)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b2bb59cf340d459d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vis_act_wam.py`](src/verify_vis_act_wam.py), [`lean/VisActWam.lean`](lean/VisActWam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yingnan Guo, Jintao Kong, Zedong Chu, Minghua Luo, Zhicheng Liu, Yanfen Shen, Weihuang Chen, Yu Zhang, Xiaolong Wu, Mu Xu ([arXiv:2612.05977](https://arxiv.org/abs/2612.05977), *Beyond Joint Generation: Learning Visual--Action Consistency in World Action Models for Cross-Embodiment Navigation*) study Beyond Joint Generation: Learning Visual--Action Consistency in World Action Models for Cross-Embodiment Navigation.

## Our Verified Contribution

1. **Universal Joint Visual-Action Consistency Margin proving bounded visual rollout drift `eVis <= bVis` and action-consistency residual `eAct <= bAct` bound total navigation mismatch `eVis + eAct <= bVis + bAct` with additive slack conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cross-Embodiment WAM Visual-Action Consistency Error Bound) (Python `0/0/0`, `b2bb59cf340d459d`):** exact-Q/integer verification.
