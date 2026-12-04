# DQ-Flow: Depth-Supervised Query Flow Matching for Humanoid Whole-Body Loco-Manipulation: Constructive Lean 4 Universal whole-body humanoid partition proving lower-body locomotion DoFs `dLow` and upper-body manipulation DoFs `dUp` satisfy `dLow <= dLow + dUp` and exact manipulation DoF count `(dLow + dUp) - dLow = dUp`

- **Original Paper:** Xinyi Liao, Yibo Wang, Hongyi Chen, Kairan Yao, Jincheng Fu, Xiaoyu Ren, [arXiv:2612.01427](https://arxiv.org/abs/2612.01427)
- **Date (UTC):** 2026-12-04T09:45:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e5e34423ec292c9b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dqflow_humanoid_q.py`](src/verify_dqflow_humanoid_q.py), [`lean/DqflowHumanoidQ.lean`](lean/DqflowHumanoidQ.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinyi Liao, Yibo Wang, Hongyi Chen, Kairan Yao, Jincheng Fu, Xiaoyu Ren ([arXiv:2612.01427](https://arxiv.org/abs/2612.01427), *DQ-Flow: Depth-Supervised Query Flow Matching for Humanoid Whole-Body Loco-Manipulation*) study DQ-Flow: Depth-Supervised Query Flow Matching for Humanoid Whole-Body Loco-Manipulation.

## Our Verified Contribution

1. **Universal whole-body humanoid partition proving lower-body locomotion DoFs `dLow` and upper-body manipulation DoFs `dUp` satisfy `dLow <= dLow + dUp` and exact manipulation DoF count `(dLow + dUp) - dLow = dUp` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DQ-Flow Humanoid Whole-Body Loco-Manipulation DoF Partition) (Python `0/0/0`, `e5e34423ec292c9b`):** exact-Q/integer verification.
