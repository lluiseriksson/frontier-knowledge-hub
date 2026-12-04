# Sweep #5461 — CoReSplat: Coverage-Aware Scaffold Refinement for Feed-Forward 3D Gaussian Splatting: Constructive Lean 4 Universal Scaffold-Anchor Refinement Bound proving adding `aRef >= 1` coverage-driven anchors (`a0 + aRef <= aCap`) strictly boosts geometric density `a0 < a0 + aRef` while remaining inside memory cap `aCap` (`arXiv:2612.05662`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Haoren Zheng, Ruisi Zhao, Zechuan Zhang, Zongxin Yang, Yi Yang ([arXiv:2612.05662](https://arxiv.org/abs/2612.05662))
- **Contribution:** `contributions/2026-12-04_coresplat-3dgs-lean` (#5297)
- **Verification:** Python `0/0/0` (`89a52c945f51f038`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Scaffold-Anchor Refinement Bound proving adding `aRef >= 1` coverage-driven anchors (`a0 + aRef <= aCap`) strictly boosts geometric density `a0 < a0 + aRef` while remaining inside memory cap `aCap` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CoReSplat Coverage-Aware 3DGS Scaffold-Anchor Budget Bound) (`0/0/0`):** exact arithmetic audit (`89a52c945f51f038`).
