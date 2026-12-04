# Where and How Far: Geometry-Aware Completion for Amodal Segmentation: Constructive Lean 4 Universal amodal-mask decomposition proving full amodal area equals visible modal area plus occluded completion area with `aVis <= aVis + aOcc` and `(aVis + aOcc) - aVis = aOcc`

- **Original Paper:** Xinyue Chen, Jiayuan Huang, Chao Wang, Chengan Che, Sophia Tsoka, Luis C. Garcia-Peraza-Herrera, [arXiv:2612.01731](https://arxiv.org/abs/2612.01731)
- **Date (UTC):** 2026-12-04T09:44:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6627ab89ff8120c3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_amodal_geom_complete.py`](src/verify_amodal_geom_complete.py), [`lean/AmodalGeomComplete.lean`](lean/AmodalGeomComplete.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinyue Chen, Jiayuan Huang, Chao Wang, Chengan Che, Sophia Tsoka, Luis C. Garcia-Peraza-Herrera ([arXiv:2612.01731](https://arxiv.org/abs/2612.01731), *Where and How Far: Geometry-Aware Completion for Amodal Segmentation*) study Where and How Far: Geometry-Aware Completion for Amodal Segmentation.

## Our Verified Contribution

1. **Universal amodal-mask decomposition proving full amodal area equals visible modal area plus occluded completion area with `aVis <= aVis + aOcc` and `(aVis + aOcc) - aVis = aOcc` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Geometry-Aware Amodal Segmentation Visible-Occluded Conservation) (Python `0/0/0`, `6627ab89ff8120c3`):** exact-Q/integer verification.
