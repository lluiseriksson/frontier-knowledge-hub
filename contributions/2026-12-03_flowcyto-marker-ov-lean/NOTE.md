# Does Cross-Panel Pretraining Transfer Under Marker Heterogeneity? A Large-Scale Empirical Study in Clinical Flow Cytometry: Constructive Lean 4 Universal cross-panel partition identity proving shared markers plus panel-specific unshared markers equal total union marker dimension (`s + (m1 - s) + (m2 - s) = m1 + m2 - s` for `s <= m1, s <= m2`)

- **Original Paper:** Zixin Zhuang, Benjamin S. Mashford, T. Daniel Andrews, [arXiv:2612.01058](https://arxiv.org/abs/2612.01058)
- **Date (UTC):** 2026-12-04T02:34:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2eaf88472eb76339`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flowcyto_marker_ov.py`](src/verify_flowcyto_marker_ov.py), [`lean/FlowcytoMarkerOv.lean`](lean/FlowcytoMarkerOv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zixin Zhuang, Benjamin S. Mashford, T. Daniel Andrews ([arXiv:2612.01058](https://arxiv.org/abs/2612.01058), *Does Cross-Panel Pretraining Transfer Under Marker Heterogeneity? A Large-Scale Empirical Study in Clinical Flow Cytometry*) study Does Cross-Panel Pretraining Transfer Under Marker Heterogeneity? A Large-Scale Empirical Study in Clinical Flow Cytometry.

## Our Verified Contribution

1. **Universal cross-panel partition identity proving shared markers plus panel-specific unshared markers equal total union marker dimension (`s + (m1 - s) + (m2 - s) = m1 + m2 - s` for `s <= m1, s <= m2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Clinical Flow Cytometry Cross-Panel Marker Heterogeneity Partition Law) (Python `0/0/0`, `2eaf88472eb76339`):** exact-Q/integer verification.
