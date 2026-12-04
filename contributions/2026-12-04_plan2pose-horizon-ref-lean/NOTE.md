# Plan2Pose: Prescient Downward Refinement of Symbolic Plans over Long Horizons: Constructive Lean 4 Universal Hierarchical Refinement Horizon Expansion proving positive symbolic horizon `hSym >= 1` and refinement factor `kSub >= 2` imply strict trajectory expansion `hSym < hSym * kSub`

- **Original Paper:** Daniel Swoboda, Yaoyu Chen, Louis Maiworm, Yu-Hsiao Cheng, Till Hofmann, [arXiv:2612.00532](https://arxiv.org/abs/2612.00532)
- **Date (UTC):** 2026-12-04T12:06:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1beebc9b082c6a95`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_plan2pose_horizon_ref.py`](src/verify_plan2pose_horizon_ref.py), [`lean/Plan2poseHorizonRef.lean`](lean/Plan2poseHorizonRef.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniel Swoboda, Yaoyu Chen, Louis Maiworm, Yu-Hsiao Cheng, Till Hofmann ([arXiv:2612.00532](https://arxiv.org/abs/2612.00532), *Plan2Pose: Prescient Downward Refinement of Symbolic Plans over Long Horizons*) study Plan2Pose: Prescient Downward Refinement of Symbolic Plans over Long Horizons.

## Our Verified Contribution

1. **Universal Hierarchical Refinement Horizon Expansion proving positive symbolic horizon `hSym >= 1` and refinement factor `kSub >= 2` imply strict trajectory expansion `hSym < hSym * kSub` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Plan2Pose Downward Refinement Horizon Expansion Bound) (Python `0/0/0`, `1beebc9b082c6a95`):** exact-Q/integer verification.
