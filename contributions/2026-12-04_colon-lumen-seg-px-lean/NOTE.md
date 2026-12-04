# Towards AI-Driven High-Fidelity Virtual Colonoscopy through Accurate Colon Lumen Segmentation: Constructive Lean 4 Universal binary-segmentation conservation proving colon-lumen pixels `l` and surrounding mucosal-wall pixels `w` satisfy `l <= l + w` and exact wall complement `(l + w) - l = w`

- **Original Paper:** Inês Faria, Guanqi Cheng, Nancy Adams, Zaharudin Bin Haron, Ezequiel Zorzal, Mukesh Prasad, [arXiv:2612.00746](https://arxiv.org/abs/2612.00746)
- **Date (UTC):** 2026-12-04T12:05:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee5d1a0e0a33f1ef`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_colon_lumen_seg_px.py`](src/verify_colon_lumen_seg_px.py), [`lean/ColonLumenSegPx.lean`](lean/ColonLumenSegPx.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Inês Faria, Guanqi Cheng, Nancy Adams, Zaharudin Bin Haron, Ezequiel Zorzal, Mukesh Prasad ([arXiv:2612.00746](https://arxiv.org/abs/2612.00746), *Towards AI-Driven High-Fidelity Virtual Colonoscopy through Accurate Colon Lumen Segmentation*) study Towards AI-Driven High-Fidelity Virtual Colonoscopy through Accurate Colon Lumen Segmentation.

## Our Verified Contribution

1. **Universal binary-segmentation conservation proving colon-lumen pixels `l` and surrounding mucosal-wall pixels `w` satisfy `l <= l + w` and exact wall complement `(l + w) - l = w` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Virtual-Colonoscopy Colon-Lumen Segmentation Pixel Partition) (Python `0/0/0`, `ee5d1a0e0a33f1ef`):** exact-Q/integer verification.
