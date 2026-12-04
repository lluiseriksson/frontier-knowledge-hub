# Sweep #4999 — Adapting SAM2 for Video Amodal Segmentation with Self-Guided Temporal Propagation: Constructive Lean 4 Universal Amodal-Mask Inclusion Bound proving decomposing complete amodal object area `aMod` into modal visible pixels `aVis` plus occluded pixels `aOcc` (`aVis + aOcc = aMod`) guarantees `aVis <= aMod ∧ aMod - aVis = aOcc` (`arXiv:2612.04970`)

- **Date (UTC):** 2026-12-04T18:59:50Z
- **Original author(s):** Eunjin Son, Sang Jun Lee ([arXiv:2612.04970](https://arxiv.org/abs/2612.04970))
- **Contribution:** `contributions/2026-12-04_sam2-amodal-vid-lean` (#4853)
- **Verification:** Python `0/0/0` (`c6bf9e5894e80592`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Amodal-Mask Inclusion Bound proving decomposing complete amodal object area `aMod` into modal visible pixels `aVis` plus occluded pixels `aOcc` (`aVis + aOcc = aMod`) guarantees `aVis <= aMod ∧ aMod - aVis = aOcc` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SAM2 Video Amodal Segmentation Visible-Plus-Occluded Mask Conservation) (`0/0/0`):** exact arithmetic audit (`c6bf9e5894e80592`).
