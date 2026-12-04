# Beyond Image Stitching: A Novel Formulation of Image Stitching Based on Geometric and Photometric Consistency: Constructive Lean 4 Universal strict positive-weight equivalence proving combined loss `a * eGeo + b * ePhoto = 0` (`a, b > 0`) holds IFF both geometric and photometric errors vanish (`eGeo = 0 ∧ ePhoto = 0`)

- **Original Paper:** Yuki Kondo, Takayuki Kanai, Kota Shinjo, Ken Sakurada, [arXiv:2612.03142](https://arxiv.org/abs/2612.03142)
- **Date (UTC):** 2026-12-04T02:34:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c406a4cfbbe8b489`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stitch_geo_photo.py`](src/verify_stitch_geo_photo.py), [`lean/StitchGeoPhoto.lean`](lean/StitchGeoPhoto.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuki Kondo, Takayuki Kanai, Kota Shinjo, Ken Sakurada ([arXiv:2612.03142](https://arxiv.org/abs/2612.03142), *Beyond Image Stitching: A Novel Formulation of Image Stitching Based on Geometric and Photometric Consistency*) study Beyond Image Stitching: A Novel Formulation of Image Stitching Based on Geometric and Photometric Consistency.

## Our Verified Contribution

1. **Universal strict positive-weight equivalence proving combined loss `a * eGeo + b * ePhoto = 0` (`a, b > 0`) holds IFF both geometric and photometric errors vanish (`eGeo = 0 ∧ ePhoto = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Joint Geometric and Photometric Image Stitching Consistency Zero-Loss Equivalence) (Python `0/0/0`, `c406a4cfbbe8b489`):** exact-Q/integer verification.
