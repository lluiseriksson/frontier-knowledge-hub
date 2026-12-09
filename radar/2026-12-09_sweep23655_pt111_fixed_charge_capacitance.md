# Sweep #23655 — Ensemble-dependent interfacial capacitance of Pt(111) from fixed-charge atomistic simulations (`arXiv:2612.10576`, Cycle #2534)

- **Date:** 2026-12-09
- **Paper:** *Ensemble-dependent interfacial capacitance of Pt(111) from fixed-charge atomistic simulations*, `arXiv:2612.10576` (`Electrochemical Interfacial Capacitance & Fixed-Charge Thermodynamics (cond-mat.mtrl-sci)`)
- **Contribution:** [#21424 — `contributions/2026-12-09_pt111_fixed_charge_capacitance/NOTE.md`](../contributions/2026-12-09_pt111_fixed_charge_capacitance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23560` | **Verifier SHA-256:** `19cc4cb0d5d8ffe4adb2768ad21edc9e21f41f3bf9e8abd3098703df25c9a8df`
- **Verification:** **CLEAN PASS** — `python -W error verify_pt111_fixed_charge_capacitance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Pt111FixedChargeCapacitance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q parabolic fixed-charge potential differences, inverse capacitance positivity, and charging work checks
- Formalized 20 Init-only Lean 4.36.0 theorems including quadratic_midpoint_energy_identity, instant_phi_diff, and inv_cap_pos (ALL_ZERO_BAD)
