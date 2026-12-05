# Sweep #7310 — GeoSaddle: Geometry-Guided Saddle Networks for Periodic Ion Migration: Constructive Lean 4 Universal Saddle-Search Acceleration proving geometry-guided saddle network force evaluations `1 <= sGeo` strictly fewer than conventional CI-NEB force evaluations `sNeb` (`sGeo < sNeb`) saves `sNeb - sGeo` DFT/MLIP evaluations with `1 ≤ sNeb - sGeo`, `sNeb - sGeo < sNeb`, and `(sNeb - sGeo) + sGeo = sNeb`. (`arXiv:2611.37630`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Chengrui Xu, Shyue Ping Ong ([arXiv:2611.37630](https://arxiv.org/abs/2611.37630))
- **Contribution:** `contributions/2026-12-04_geosaddle-ion-lean` (#7048)
- **Verification:** Python `0/0/0` (`fa813598a850a6f2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Saddle-Search Acceleration proving geometry-guided saddle network force evaluations `1 <= sGeo` strictly fewer than conventional CI-NEB force evaluations `sNeb` (`sGeo < sNeb`) saves `sNeb - sGeo` DFT/MLIP evaluations with `1 ≤ sNeb - sGeo`, `sNeb - sGeo < sNeb`, and `(sNeb - sGeo) + sGeo = sNeb`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GeoSaddle Periodic Ion-Migration Transition-State Force-Evaluation Speedup) (`0/0/0`):** exact arithmetic audit (`fa813598a850a6f2`).
