# Neutral pion mass and sigma spectrum in a magnetic field with a dynamical quark anomalous magnetic moment (`arXiv:2612.10425`)

- **Cycle:** `#2582` | **Contrib:** `#21472` | **Sweep:** `#23703`
- **Opportunity ID:** `OPP-2026-12-09-23608`
- **Domain:** `Chiral QCD in Magnetic Fields, Landau Levels & Quark AMM (hep-ph, nucl-th)`
- **Python Verifier (`-W error`):** [`verify_landau_anomalous_mag_moment.py`](./verify_landau_anomalous_mag_moment.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=51264348e569463b2e7b87b9628b1ab556367f4efd8f762a06b4e4e7cc0c96b0`
- **Lean 4.36.0 Module:** [`lean/LandauAnomalousMagMoment.lean`](./lean/LandauAnomalousMagMoment.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies spin-split Landau dispersion symmetry (r - a) + (r + a) = 2r, positive rational regulator R_N <= 1, and Goldstone spin-sum invariant.

- Verified 3 exact-Q Landau spin-splitting doublet, Pauli-Villars monotone regulator, and chiral limit spin-sum checks
- Formalized 20 Init-only Lean 4.36.0 theorems including landau_sq_nonneg, spin_split_center, and spin_split_gap (ALL_ZERO_BAD)
