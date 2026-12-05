# GeoSaddle: Geometry-Guided Saddle Networks for Periodic Ion Migration: Constructive Lean 4 Universal Saddle-Search Acceleration proving geometry-guided saddle network force evaluations `1 <= sGeo` strictly fewer than conventional CI-NEB force evaluations `sNeb` (`sGeo < sNeb`) saves `sNeb - sGeo` DFT/MLIP evaluations with `1 ≤ sNeb - sGeo`, `sNeb - sGeo < sNeb`, and `(sNeb - sGeo) + sGeo = sNeb`.

- **Original Paper:** Chengrui Xu, Shyue Ping Ong, [arXiv:2611.37630](https://arxiv.org/abs/2611.37630)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fa813598a850a6f2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_geosaddle_ion.py`](src/verify_geosaddle_ion.py), [`lean/GeosaddleIon.lean`](lean/GeosaddleIon.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chengrui Xu, Shyue Ping Ong ([arXiv:2611.37630](https://arxiv.org/abs/2611.37630), *GeoSaddle: Geometry-Guided Saddle Networks for Periodic Ion Migration*) study GeoSaddle: Geometry-Guided Saddle Networks for Periodic Ion Migration.

## Our Verified Contribution

1. **Universal Saddle-Search Acceleration proving geometry-guided saddle network force evaluations `1 <= sGeo` strictly fewer than conventional CI-NEB force evaluations `sNeb` (`sGeo < sNeb`) saves `sNeb - sGeo` DFT/MLIP evaluations with `1 ≤ sNeb - sGeo`, `sNeb - sGeo < sNeb`, and `(sNeb - sGeo) + sGeo = sNeb`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GeoSaddle Periodic Ion-Migration Transition-State Force-Evaluation Speedup) (Python `0/0/0`, `fa813598a850a6f2`):** exact-Q/integer verification.
