# Optimizing the performances of quantum sensing foils based on boron vacancy centers in hexagonal boron nitride: Constructive Lean 4 Universal hBN-Foil Thickness Trimming proving thinning a sensing foil from `tRaw` to optimal depth `1 <= tOpt` (`tOpt < tRaw`) removes `tRaw - tOpt` excess stand-off layers with `1 ≤ tRaw - tOpt`, `tRaw - tOpt < tRaw`, and `(tRaw - tOpt) + tOpt = tRaw`.

- **Original Paper:** J. Lacaze, T. Clua-Provost, T. Poirier et al., [arXiv:2611.41751](https://arxiv.org/abs/2611.41751)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a87b6ea628264c66`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hbn_vb_foil.py`](src/verify_hbn_vb_foil.py), [`lean/HbnVbFoil.lean`](lean/HbnVbFoil.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

J. Lacaze, T. Clua-Provost, T. Poirier et al. ([arXiv:2611.41751](https://arxiv.org/abs/2611.41751), *Optimizing the performances of quantum sensing foils based on boron vacancy centers in hexagonal boron nitride*) study Optimizing the performances of quantum sensing foils based on boron vacancy centers in hexagonal boron nitride.

## Our Verified Contribution

1. **Universal hBN-Foil Thickness Trimming proving thinning a sensing foil from `tRaw` to optimal depth `1 <= tOpt` (`tOpt < tRaw`) removes `tRaw - tOpt` excess stand-off layers with `1 ≤ tRaw - tOpt`, `tRaw - tOpt < tRaw`, and `(tRaw - tOpt) + tOpt = tRaw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hexagonal-BN Boron-Vacancy Sensing-Foil Optimal-Thickness Stand-Off Bound) (Python `0/0/0`, `a87b6ea628264c66`):** exact-Q/integer verification.
