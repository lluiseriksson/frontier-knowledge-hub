# Look Again, Then Trust: Question-Conditioned Zooming for Low-Resolution VLM Inference: Constructive Lean 4 Universal Selective-Zoom Compute Dominance proving encoding low-res overview `tLo` plus question-conditioned crop `tZoom` (`tLo + tZoom < tHi`) strictly cuts quadratic ViT attention `(tLo + tZoom) * (tLo + tZoom) < tHi * tHi`

- **Original Paper:** Tan N. Do, Tu A. Nguyen, Lan V. Truong, [arXiv:2612.05322](https://arxiv.org/abs/2612.05322)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ed639827bc354ff3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qcond_zoom_vlm.py`](src/verify_qcond_zoom_vlm.py), [`lean/QcondZoomVlm.lean`](lean/QcondZoomVlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tan N. Do, Tu A. Nguyen, Lan V. Truong ([arXiv:2612.05322](https://arxiv.org/abs/2612.05322), *Look Again, Then Trust: Question-Conditioned Zooming for Low-Resolution VLM Inference*) study Look Again, Then Trust: Question-Conditioned Zooming for Low-Resolution VLM Inference.

## Our Verified Contribution

1. **Universal Selective-Zoom Compute Dominance proving encoding low-res overview `tLo` plus question-conditioned crop `tZoom` (`tLo + tZoom < tHi`) strictly cuts quadratic ViT attention `(tLo + tZoom) * (tLo + tZoom) < tHi * tHi` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Question-Conditioned VLM Zooming Low-Res-Plus-Crop Compute Savings Bound) (Python `0/0/0`, `ed639827bc354ff3`):** exact-Q/integer verification.
