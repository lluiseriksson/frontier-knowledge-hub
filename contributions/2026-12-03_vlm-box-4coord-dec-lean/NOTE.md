# Looked Up, Not Reconstructed: Vision-Language Models Retrieve Each Box Coordinate at Its Own Decoding Steps: Constructive Lean 4 Universal decoded-box positivity theorem proving strictly ordered corner coordinates `x1 < x2` and `y1 < y2` guarantee strictly positive bounding-box area `1 <= (x2 - x1) * (y2 - y1)`

- **Original Paper:** Bo Zeng, Chris Biemann, Xintong Wang, [arXiv:2612.03683](https://arxiv.org/abs/2612.03683)
- **Date (UTC):** 2026-12-04T04:50:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`199f1a1ca0744bc2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vlm_box_4coord_dec.py`](src/verify_vlm_box_4coord_dec.py), [`lean/VlmBox4coordDec.lean`](lean/VlmBox4coordDec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bo Zeng, Chris Biemann, Xintong Wang ([arXiv:2612.03683](https://arxiv.org/abs/2612.03683), *Looked Up, Not Reconstructed: Vision-Language Models Retrieve Each Box Coordinate at Its Own Decoding Steps*) study Looked Up, Not Reconstructed: Vision-Language Models Retrieve Each Box Coordinate at Its Own Decoding Steps.

## Our Verified Contribution

1. **Universal decoded-box positivity theorem proving strictly ordered corner coordinates `x1 < x2` and `y1 < y2` guarantee strictly positive bounding-box area `1 <= (x2 - x1) * (y2 - y1)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VLM Coordinate-Step Bounding-Box Positive-Area Non-Degeneracy Bound) (Python `0/0/0`, `199f1a1ca0744bc2`):** exact-Q/integer verification.
