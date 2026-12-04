# Action from a Reference Image: Constructive Lean 4 Universal spatial-disambiguation bound proving specifying a reference box strictly inside the scene (`0 < wBox < wScene` and `0 < hBox <= hScene`) strictly reduces spatial search area (`wBox * hBox < wScene * hScene`)

- **Original Paper:** Yuhan Qi, Chiacheng Chang, Shijie Zhang, Ruoxi Du, Kairui Zhou, Haoze Jiang, [arXiv:2612.03827](https://arxiv.org/abs/2612.03827)
- **Date (UTC):** 2026-12-04T02:34:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a92918170ea6f3c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_refwam_spatial_box.py`](src/verify_refwam_spatial_box.py), [`lean/RefwamSpatialBox.lean`](lean/RefwamSpatialBox.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuhan Qi, Chiacheng Chang, Shijie Zhang, Ruoxi Du, Kairui Zhou, Haoze Jiang ([arXiv:2612.03827](https://arxiv.org/abs/2612.03827), *Action from a Reference Image*) study Action from a Reference Image.

## Our Verified Contribution

1. **Universal spatial-disambiguation bound proving specifying a reference box strictly inside the scene (`0 < wBox < wScene` and `0 < hBox <= hScene`) strictly reduces spatial search area (`wBox * hBox < wScene * hScene`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RefWAM Reference-Image Spatial-Target Ambiguity Reduction Bound) (Python `0/0/0`, `5a92918170ea6f3c`):** exact-Q/integer verification.
