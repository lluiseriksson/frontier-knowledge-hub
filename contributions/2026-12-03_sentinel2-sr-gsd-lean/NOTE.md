# Evaluating Super-Resolution Models for Real-World Sentinel-2 Applications: A Case Study: Constructive Lean 4 Universal constant-reflectance downsampling conservation (`(k * k * c) / (k * k) = c` for `0 < k`) and strict quadratic pixel-density growth (`k1 < k2 => k1^2 < k2^2`)

- **Original Paper:** Ron Mühlhaus, Sandeep Kumar Jangir, Cecilia Curreli, Paul Karlshöfer, Daniel Cremers, [arXiv:2612.01662](https://arxiv.org/abs/2612.01662)
- **Date (UTC):** 2026-12-04T02:34:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0cb829b09e549677`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_sentinel2_sr_gsd.py`](src/verify_sentinel2_sr_gsd.py), [`lean/Sentinel2SrGsd.lean`](lean/Sentinel2SrGsd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ron Mühlhaus, Sandeep Kumar Jangir, Cecilia Curreli, Paul Karlshöfer, Daniel Cremers ([arXiv:2612.01662](https://arxiv.org/abs/2612.01662), *Evaluating Super-Resolution Models for Real-World Sentinel-2 Applications: A Case Study*) study Evaluating Super-Resolution Models for Real-World Sentinel-2 Applications: A Case Study.

## Our Verified Contribution

1. **Universal constant-reflectance downsampling conservation (`(k * k * c) / (k * k) = c` for `0 < k`) and strict quadratic pixel-density growth (`k1 < k2 => k1^2 < k2^2`) (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sentinel-2 Super-Resolution Quadratic Pixel-Density and Reflectance Conservation) (Python `0/0/0`, `0cb829b09e549677`):** exact-Q/integer verification.
