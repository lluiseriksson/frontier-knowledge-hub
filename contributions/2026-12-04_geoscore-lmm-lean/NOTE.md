# GeoSCORE: Geometry-Aware Scoring for Structured Visual Prediction in Large Multimodal Models: Constructive Lean 4 Universal structured-scoring additivity proving adding a positive geometric-consistency term (`1 <= sGeom`) strictly lifts total GeoSCORE above semantic alignment alone (`sSem < sSem + sGeom`)

- **Original Paper:** Thanh-Dat Truong, Huu-Thien Tran, Nemanja Djuric, Marios Savvides, Khoa Luu, [arXiv:2612.02022](https://arxiv.org/abs/2612.02022)
- **Date (UTC):** 2026-12-04T09:44:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fdfa9e6095d5eb52`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_geoscore_lmm.py`](src/verify_geoscore_lmm.py), [`lean/GeoscoreLmm.lean`](lean/GeoscoreLmm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Thanh-Dat Truong, Huu-Thien Tran, Nemanja Djuric, Marios Savvides, Khoa Luu ([arXiv:2612.02022](https://arxiv.org/abs/2612.02022), *GeoSCORE: Geometry-Aware Scoring for Structured Visual Prediction in Large Multimodal Models*) study GeoSCORE: Geometry-Aware Scoring for Structured Visual Prediction in Large Multimodal Models.

## Our Verified Contribution

1. **Universal structured-scoring additivity proving adding a positive geometric-consistency term (`1 <= sGeom`) strictly lifts total GeoSCORE above semantic alignment alone (`sSem < sSem + sGeom`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GeoSCORE Geometry-Aware Composite Visual-Score Enrichment Law) (Python `0/0/0`, `fdfa9e6095d5eb52`):** exact-Q/integer verification.
