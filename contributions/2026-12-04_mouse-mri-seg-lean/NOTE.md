# A Self-Supervised Framework for Automated Mouse Brain Extraction in Data-Constrained MRI Studies: Constructive Lean 4 Universal Dice Overlap Unit Bound proving voxel overlap `tp <= a` and `tp <= b` satisfies `2 * tp <= a + b` with exact unity `2 * tp = a + b` iff predicted and reference masks coincide (`a = tp ∧ b = tp`)

- **Original Paper:** Tayyab Ali, Xin Huang, Miroslaw Janowski, Guanda Qiao, Lei Zhang, [arXiv:2612.04663](https://arxiv.org/abs/2612.04663)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3a613ea1a0f8ca00`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mouse_mri_seg.py`](src/verify_mouse_mri_seg.py), [`lean/MouseMriSeg.lean`](lean/MouseMriSeg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tayyab Ali, Xin Huang, Miroslaw Janowski, Guanda Qiao, Lei Zhang ([arXiv:2612.04663](https://arxiv.org/abs/2612.04663), *A Self-Supervised Framework for Automated Mouse Brain Extraction in Data-Constrained MRI Studies*) study A Self-Supervised Framework for Automated Mouse Brain Extraction in Data-Constrained MRI Studies.

## Our Verified Contribution

1. **Universal Dice Overlap Unit Bound proving voxel overlap `tp <= a` and `tp <= b` satisfies `2 * tp <= a + b` with exact unity `2 * tp = a + b` iff predicted and reference masks coincide (`a = tp ∧ b = tp`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Self-Supervised Mouse Brain MRI Extraction Dice Overlap Law) (Python `0/0/0`, `3a613ea1a0f8ca00`):** exact-Q/integer verification.
