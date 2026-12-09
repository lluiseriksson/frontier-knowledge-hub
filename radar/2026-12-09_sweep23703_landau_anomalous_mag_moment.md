# Sweep #23703 — Neutral pion mass and sigma spectrum in a magnetic field with a dynamical quark anomalous magnetic moment (`arXiv:2612.10425`, Cycle #2582)

- **Date:** 2026-12-09
- **Paper:** *Neutral pion mass and sigma spectrum in a magnetic field with a dynamical quark anomalous magnetic moment*, `arXiv:2612.10425` (`Chiral QCD in Magnetic Fields, Landau Levels & Quark AMM (hep-ph, nucl-th)`)
- **Contribution:** [#21472 — `contributions/2026-12-09_landau_anomalous_mag_moment/NOTE.md`](../contributions/2026-12-09_landau_anomalous_mag_moment/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23608` | **Verifier SHA-256:** `51264348e569463b2e7b87b9628b1ab556367f4efd8f762a06b4e4e7cc0c96b0`
- **Verification:** **CLEAN PASS** — `python -W error verify_landau_anomalous_mag_moment.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LandauAnomalousMagMoment.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Landau spin-splitting doublet, Pauli-Villars monotone regulator, and chiral limit spin-sum checks
- Formalized 20 Init-only Lean 4.36.0 theorems including landau_sq_nonneg, spin_split_center, and spin_split_gap (ALL_ZERO_BAD)
