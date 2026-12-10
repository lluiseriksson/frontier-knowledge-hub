# Quasilocal restricted phase space thermodynamics for a radially moving observer (`arXiv:2612.09828`)

- **Cycle:** `#2822` | **Contrib:** `#23212` | **Sweep:** `#25723`
- **Opportunity ID:** `OPP-2026-12-10-25628`
- **Domain:** `Black Hole Thermodynamics & Relativity, Quasilocal Moving Observers (gr-qc, hep-th)`
- **Python Verifier (`-W error`):** [`verify_quasilocal_moving_thermo.py`](./verify_quasilocal_moving_thermo.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a7870a0ede937f1d4905613696aa66adbb7dbbda59eac3ab107a5ea03192af39`
- **Lean 4.36.0 Module:** [`lean/QuasilocalMovingThermo.lean`](./lean/QuasilocalMovingThermo.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Euler + Gibbs-Duhem tangent decomposition (E0=17/2, dE=61/20), O(v^2) Tolman sign-flip at f=1/4 (101/100 -> 1 -> 99/100), and RN horizon f(4)=0 (f'=3/16).

- Verified 3 exact-Q suites covering restricted phase space Euler/Gibbs-Duhem identity, moving-observer Tolman-Ehrenfest redshift Taylor expansion, and RN metric partials
- Formalized 20 Init-only Lean 4.36.0 theorems including euler_discrete_split, boost_energy_reduction, and gibbs_duhem_zero_conservation (ALL_ZERO_BAD)
