# Sweep #25723 — Quasilocal restricted phase space thermodynamics for a radially moving observer (`arXiv:2612.09828`, Cycle #2822)

- **Date:** 2026-12-10
- **Paper:** *Quasilocal restricted phase space thermodynamics for a radially moving observer*, `arXiv:2612.09828` (`Black Hole Thermodynamics & Relativity, Quasilocal Moving Observers (gr-qc, hep-th)`)
- **Contribution:** [#23212 — `contributions/2026-12-10_quasilocal_moving_observer_thermodynamics/NOTE.md`](../contributions/2026-12-10_quasilocal_moving_observer_thermodynamics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25628` | **Verifier SHA-256:** `a7870a0ede937f1d4905613696aa66adbb7dbbda59eac3ab107a5ea03192af39`
- **Verification:** **CLEAN PASS** — `python -W error verify_quasilocal_moving_thermo.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuasilocalMovingThermo.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering restricted phase space Euler/Gibbs-Duhem identity, moving-observer Tolman-Ehrenfest redshift Taylor expansion, and RN metric partials
- Formalized 20 Init-only Lean 4.36.0 theorems including euler_discrete_split, boost_energy_reduction, and gibbs_duhem_zero_conservation (ALL_ZERO_BAD)
