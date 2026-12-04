# CoLE: Coordinated Learning and Evolution of Acceleration Policies for Video Diffusion: Constructive Lean 4 Universal Diffusion-Step Acceleration Bound proving skipping `sSkip >= 1` redundant DiT denoising blocks (`sRun + sSkip = sFull`) strictly reduces total inference cost `sRun * cBlk < sFull * cBlk` for per-block cost `cBlk >= 1`

- **Original Paper:** Houze Zhu, Yuan Zhang, Tao Huang, [arXiv:2612.05037](https://arxiv.org/abs/2612.05037)
- **Date (UTC):** 2026-12-04T19:00:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9d78e549e8b968f2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cole_vid_diff.py`](src/verify_cole_vid_diff.py), [`lean/ColeVidDiff.lean`](lean/ColeVidDiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Houze Zhu, Yuan Zhang, Tao Huang ([arXiv:2612.05037](https://arxiv.org/abs/2612.05037), *CoLE: Coordinated Learning and Evolution of Acceleration Policies for Video Diffusion*) study CoLE: Coordinated Learning and Evolution of Acceleration Policies for Video Diffusion.

## Our Verified Contribution

1. **Universal Diffusion-Step Acceleration Bound proving skipping `sSkip >= 1` redundant DiT denoising blocks (`sRun + sSkip = sFull`) strictly reduces total inference cost `sRun * cBlk < sFull * cBlk` for per-block cost `cBlk >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CoLE Video-Diffusion Coordinated Step-Skip Acceleration Bound) (Python `0/0/0`, `9d78e549e8b968f2`):** exact-Q/integer verification.
