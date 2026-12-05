# Testing single-screen lensing with chromatic astrometry and delay drifts: Constructive Lean 4 Universal Single-Screen Delay Drift Split proving observed arrival-delay drift magnitude `dTot` bounded by achromatic geometric curvature term `1 <= dGeo` plus frequency-dependent dispersive plasma term `1 <= dDisp` (`dGeo + dDisp = dTot`) satisfies `2 <= dTot`, `dGeo < dTot`, and `dTot - dGeo = dDisp`.

- **Original Paper:** Jiabao Guo, [arXiv:2611.38098](https://arxiv.org/abs/2611.38098)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a103f36e411e0e2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chrom_lens_drift.py`](src/verify_chrom_lens_drift.py), [`lean/ChromLensDrift.lean`](lean/ChromLensDrift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiabao Guo ([arXiv:2611.38098](https://arxiv.org/abs/2611.38098), *Testing single-screen lensing with chromatic astrometry and delay drifts*) study Testing single-screen lensing with chromatic astrometry and delay drifts.

## Our Verified Contribution

1. **Universal Single-Screen Delay Drift Split proving observed arrival-delay drift magnitude `dTot` bounded by achromatic geometric curvature term `1 <= dGeo` plus frequency-dependent dispersive plasma term `1 <= dDisp` (`dGeo + dDisp = dTot`) satisfies `2 <= dTot`, `dGeo < dTot`, and `dTot - dGeo = dDisp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Single-Screen Chromatic Astrometry & Delay-Drift Decomposition) (Python `0/0/0`, `5a103f36e411e0e2`):** exact-Q/integer verification.
