# Disentangling 3D Gestalt Completion and Dual-Uncertainty Blind-Spot Reasoning in Autonomous Driving: Constructive Lean 4 Universal Blind-Spot Voxel Conservation proving directly observed scene voxels `vObs` plus occluded blind-spot voxels `vBlind` (`vObs + vBlind = vTot`) satisfy `vObs <= vTot ∧ vTot - vObs = vBlind`

- **Original Paper:** Zhenyu Li, [arXiv:2612.05038](https://arxiv.org/abs/2612.05038)
- **Date (UTC):** 2026-12-04T19:00:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`136a584dd2e5b177`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gestalt_blindspot.py`](src/verify_gestalt_blindspot.py), [`lean/GestaltBlindspot.lean`](lean/GestaltBlindspot.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhenyu Li ([arXiv:2612.05038](https://arxiv.org/abs/2612.05038), *Disentangling 3D Gestalt Completion and Dual-Uncertainty Blind-Spot Reasoning in Autonomous Driving*) study Disentangling 3D Gestalt Completion and Dual-Uncertainty Blind-Spot Reasoning in Autonomous Driving.

## Our Verified Contribution

1. **Universal Blind-Spot Voxel Conservation proving directly observed scene voxels `vObs` plus occluded blind-spot voxels `vBlind` (`vObs + vBlind = vTot`) satisfy `vObs <= vTot ∧ vTot - vObs = vBlind` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Autonomous Driving 3D Gestalt Completion Observed-vs-Blind-Spot Conservation) (Python `0/0/0`, `136a584dd2e5b177`):** exact-Q/integer verification.
