# Physics-Informed Adaptive Weighted Reconstruction for Drift Error Correction of Magnetic-Array Current Sensors: Constructive Lean 4 Universal Array-Wide Drift Reduction proving adaptive weighted correction lowering per-sensor drift error `eCorr < eRaw` across `1 <= nSen` Hall/TMR probes strictly decreases cumulative array error `nSen * eCorr < nSen * eRaw` by exact `nSen * (eRaw - eCorr)`.

- **Original Paper:** Keyu Hou, Zhengwei Qu, Xiaohu Liu, Shisong Li, [arXiv:2612.05514](https://arxiv.org/abs/2612.05514)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c869000b34aaffee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_magarr_drift_rc.py`](src/verify_magarr_drift_rc.py), [`lean/MagarrDriftRc.lean`](lean/MagarrDriftRc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Keyu Hou, Zhengwei Qu, Xiaohu Liu, Shisong Li ([arXiv:2612.05514](https://arxiv.org/abs/2612.05514), *Physics-Informed Adaptive Weighted Reconstruction for Drift Error Correction of Magnetic-Array Current Sensors*) study Physics-Informed Adaptive Weighted Reconstruction for Drift Error Correction of Magnetic-Array Current Sensors.

## Our Verified Contribution

1. **Universal Array-Wide Drift Reduction proving adaptive weighted correction lowering per-sensor drift error `eCorr < eRaw` across `1 <= nSen` Hall/TMR probes strictly decreases cumulative array error `nSen * eCorr < nSen * eRaw` by exact `nSen * (eRaw - eCorr)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Magnetic-Array Current Sensor Adaptive Drift-Error Reduction) (Python `0/0/0`, `c869000b34aaffee`):** exact-Q/integer verification.
