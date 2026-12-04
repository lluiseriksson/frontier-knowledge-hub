# TachinPose-VET: Egocentric 3D Hand Tracking with Vision, Electromagnetic, and Tactile Sensing: Constructive Lean 4 Universal Trimodal Sensor-Observability Expansion proving augmenting `cVis` visual landmarks with positive EM `cEm >= 1` and tactile `cTac >= 1` measurements (`cVis + cEm + cTac = cTot`) strictly enlarges total hand-state observables `cVis + 2 <= cTot`

- **Original Paper:** Baojun Guo, Yingtian Xu, Yi Liu, Liangsong Lu, Qing Zhu, Ziqi Zhang, Siyuan Wang, Yuan Yin, Jiancheng Lai, [arXiv:2612.04906](https://arxiv.org/abs/2612.04906)
- **Date (UTC):** 2026-12-04T18:59:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8a04d54984870246`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tachinpose_vet.py`](src/verify_tachinpose_vet.py), [`lean/TachinposeVet.lean`](lean/TachinposeVet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Baojun Guo, Yingtian Xu, Yi Liu, Liangsong Lu, Qing Zhu, Ziqi Zhang, Siyuan Wang, Yuan Yin, Jiancheng Lai ([arXiv:2612.04906](https://arxiv.org/abs/2612.04906), *TachinPose-VET: Egocentric 3D Hand Tracking with Vision, Electromagnetic, and Tactile Sensing*) study TachinPose-VET: Egocentric 3D Hand Tracking with Vision, Electromagnetic, and Tactile Sensing.

## Our Verified Contribution

1. **Universal Trimodal Sensor-Observability Expansion proving augmenting `cVis` visual landmarks with positive EM `cEm >= 1` and tactile `cTac >= 1` measurements (`cVis + cEm + cTac = cTot`) strictly enlarges total hand-state observables `cVis + 2 <= cTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TachinPose-VET Trimodal Vision-EM-Tactile Observation Fusion Bound) (Python `0/0/0`, `8a04d54984870246`):** exact-Q/integer verification.
