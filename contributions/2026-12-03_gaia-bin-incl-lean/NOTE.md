# Inclination Information and Orientation Reconstruction for Gaia Astrometric Binaries: Constructive Lean 4 Universal orbital-projection bound proving foreshortening semi-minor axis `b <= a` guarantees `b * b <= a * a`, certifying nonnegative squared projected eccentricity `a * a - b * b`

- **Original Paper:** Yiyang Guo, Fabo Feng, Xiaohu Yang, [arXiv:2612.01890](https://arxiv.org/abs/2612.01890)
- **Date (UTC):** 2026-12-04T07:17:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8f4fd6d581012931`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_bin_incl.py`](src/verify_gaia_bin_incl.py), [`lean/GaiaBinIncl.lean`](lean/GaiaBinIncl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yiyang Guo, Fabo Feng, Xiaohu Yang ([arXiv:2612.01890](https://arxiv.org/abs/2612.01890), *Inclination Information and Orientation Reconstruction for Gaia Astrometric Binaries*) study Inclination Information and Orientation Reconstruction for Gaia Astrometric Binaries.

## Our Verified Contribution

1. **Universal orbital-projection bound proving foreshortening semi-minor axis `b <= a` guarantees `b * b <= a * a`, certifying nonnegative squared projected eccentricity `a * a - b * b` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia Astrometric-Binary Projected Semi-Axis Monotonicity Bound) (Python `0/0/0`, `8f4fd6d581012931`):** exact-Q/integer verification.
