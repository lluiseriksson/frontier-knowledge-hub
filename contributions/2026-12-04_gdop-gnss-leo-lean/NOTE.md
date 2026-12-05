# Fast GDOP-Aware GNSS/LEO Measurement Selection via Cached Tetrahedral-Volume Geometry: Constructive Lean 4 Universal Cached-Volume Evaluation Savings proving cached tetrahedral evaluation cost `tCache < tFull` across `1 <= S` satellite quartets strictly lowers total compute `S * tCache < S * tFull` by exact savings `S * (tFull - tCache)`

- **Original Paper:** Abdelgabar Ahmed, Nour Kouzayha, Tarig Ballal, Tareq Y. Al-Naffouri, [arXiv:2612.06152](https://arxiv.org/abs/2612.06152)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc65b6b3f40a0c3d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gdop_gnss_leo.py`](src/verify_gdop_gnss_leo.py), [`lean/GdopGnssLeo.lean`](lean/GdopGnssLeo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abdelgabar Ahmed, Nour Kouzayha, Tarig Ballal, Tareq Y. Al-Naffouri ([arXiv:2612.06152](https://arxiv.org/abs/2612.06152), *Fast GDOP-Aware GNSS/LEO Measurement Selection via Cached Tetrahedral-Volume Geometry*) study Fast GDOP-Aware GNSS/LEO Measurement Selection via Cached Tetrahedral-Volume Geometry.

## Our Verified Contribution

1. **Universal Cached-Volume Evaluation Savings proving cached tetrahedral evaluation cost `tCache < tFull` across `1 <= S` satellite quartets strictly lowers total compute `S * tCache < S * tFull` by exact savings `S * (tFull - tCache)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cached Tetrahedral-Volume GNSS/LEO GDOP Speedup Law) (Python `0/0/0`, `bc65b6b3f40a0c3d`):** exact-Q/integer verification.
