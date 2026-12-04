# Adapting SAM2 for Video Amodal Segmentation with Self-Guided Temporal Propagation: Constructive Lean 4 Universal Amodal-Mask Inclusion Bound proving decomposing complete amodal object area `aMod` into modal visible pixels `aVis` plus occluded pixels `aOcc` (`aVis + aOcc = aMod`) guarantees `aVis <= aMod ∧ aMod - aVis = aOcc`

- **Original Paper:** Eunjin Son, Sang Jun Lee, [arXiv:2612.04970](https://arxiv.org/abs/2612.04970)
- **Date (UTC):** 2026-12-04T18:59:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c6bf9e5894e80592`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sam2_amodal_vid.py`](src/verify_sam2_amodal_vid.py), [`lean/Sam2AmodalVid.lean`](lean/Sam2AmodalVid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eunjin Son, Sang Jun Lee ([arXiv:2612.04970](https://arxiv.org/abs/2612.04970), *Adapting SAM2 for Video Amodal Segmentation with Self-Guided Temporal Propagation*) study Adapting SAM2 for Video Amodal Segmentation with Self-Guided Temporal Propagation.

## Our Verified Contribution

1. **Universal Amodal-Mask Inclusion Bound proving decomposing complete amodal object area `aMod` into modal visible pixels `aVis` plus occluded pixels `aOcc` (`aVis + aOcc = aMod`) guarantees `aVis <= aMod ∧ aMod - aVis = aOcc` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SAM2 Video Amodal Segmentation Visible-Plus-Occluded Mask Conservation) (Python `0/0/0`, `c6bf9e5894e80592`):** exact-Q/integer verification.
