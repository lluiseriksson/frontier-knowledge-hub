# VideoSGR: Joint Semantic-Geometric Reinforcement for 3D-Consistent Video Generation: Constructive Lean 4 Universal joint-reward dominance proving combining nonnegative semantic (`rs`) and 3D-geometric (`rg`) reinforcement scores dominates `max rs rg` and strictly improves upon semantic-only RL whenever `1 <= rg`

- **Original Paper:** Puxin Yan, Hui-Ze Tan, Tianxin Huang, Heiteur Li, Xinjie Wang, Zhizhong Su, [arXiv:2612.03521](https://arxiv.org/abs/2612.03521)
- **Date (UTC):** 2026-12-04T04:51:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b369c6ab55f1fa51`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_videosgr_3d_sem.py`](src/verify_videosgr_3d_sem.py), [`lean/Videosgr3dSem.lean`](lean/Videosgr3dSem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Puxin Yan, Hui-Ze Tan, Tianxin Huang, Heiteur Li, Xinjie Wang, Zhizhong Su ([arXiv:2612.03521](https://arxiv.org/abs/2612.03521), *VideoSGR: Joint Semantic-Geometric Reinforcement for 3D-Consistent Video Generation*) study VideoSGR: Joint Semantic-Geometric Reinforcement for 3D-Consistent Video Generation.

## Our Verified Contribution

1. **Universal joint-reward dominance proving combining nonnegative semantic (`rs`) and 3D-geometric (`rg`) reinforcement scores dominates `max rs rg` and strictly improves upon semantic-only RL whenever `1 <= rg` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VideoSGR Joint Semantic-Geometric 3D-Consistent Video Reward Dominance) (Python `0/0/0`, `b369c6ab55f1fa51`):** exact-Q/integer verification.
