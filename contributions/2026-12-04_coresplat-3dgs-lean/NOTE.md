# CoReSplat: Coverage-Aware Scaffold Refinement for Feed-Forward 3D Gaussian Splatting: Constructive Lean 4 Universal Scaffold-Anchor Refinement Bound proving adding `aRef >= 1` coverage-driven anchors (`a0 + aRef <= aCap`) strictly boosts geometric density `a0 < a0 + aRef` while remaining inside memory cap `aCap`

- **Original Paper:** Haoren Zheng, Ruisi Zhao, Zechuan Zhang, Zongxin Yang, Yi Yang, [arXiv:2612.05662](https://arxiv.org/abs/2612.05662)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`89a52c945f51f038`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_coresplat_3dgs.py`](src/verify_coresplat_3dgs.py), [`lean/Coresplat3dgs.lean`](lean/Coresplat3dgs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoren Zheng, Ruisi Zhao, Zechuan Zhang, Zongxin Yang, Yi Yang ([arXiv:2612.05662](https://arxiv.org/abs/2612.05662), *CoReSplat: Coverage-Aware Scaffold Refinement for Feed-Forward 3D Gaussian Splatting*) study CoReSplat: Coverage-Aware Scaffold Refinement for Feed-Forward 3D Gaussian Splatting.

## Our Verified Contribution

1. **Universal Scaffold-Anchor Refinement Bound proving adding `aRef >= 1` coverage-driven anchors (`a0 + aRef <= aCap`) strictly boosts geometric density `a0 < a0 + aRef` while remaining inside memory cap `aCap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CoReSplat Coverage-Aware 3DGS Scaffold-Anchor Budget Bound) (Python `0/0/0`, `89a52c945f51f038`):** exact-Q/integer verification.
