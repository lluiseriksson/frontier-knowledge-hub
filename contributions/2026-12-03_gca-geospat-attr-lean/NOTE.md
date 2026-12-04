# How, Not What: Attributing Downstream Predictions to Named Concepts in Geospatial Foundation Model Embeddings: Constructive Lean 4 Universal additive concept-attribution completeness proving `base + c1 + c2 + c3 = pred` holds IFF named concept attributions sum to exact prediction shift `c1 + c2 + c3 = pred - base`

- **Original Paper:** Yuya Kawakami, Kwan-Liu Ma, [arXiv:2612.03331](https://arxiv.org/abs/2612.03331)
- **Date (UTC):** 2026-12-04T04:51:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`699ba430571b5d53`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gca_geospat_attr.py`](src/verify_gca_geospat_attr.py), [`lean/GcaGeospatAttr.lean`](lean/GcaGeospatAttr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuya Kawakami, Kwan-Liu Ma ([arXiv:2612.03331](https://arxiv.org/abs/2612.03331), *How, Not What: Attributing Downstream Predictions to Named Concepts in Geospatial Foundation Model Embeddings*) study How, Not What: Attributing Downstream Predictions to Named Concepts in Geospatial Foundation Model Embeddings.

## Our Verified Contribution

1. **Universal additive concept-attribution completeness proving `base + c1 + c2 + c3 = pred` holds IFF named concept attributions sum to exact prediction shift `c1 + c2 + c3 = pred - base` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Geospatial Concept Attribution Additive Efficiency-Completeness Identity) (Python `0/0/0`, `699ba430571b5d53`):** exact-Q/integer verification.
