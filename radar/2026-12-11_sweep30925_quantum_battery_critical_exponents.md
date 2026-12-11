# Sweep #30925 — Quantum-Battery Readout of Spatial and Dynamical Critical Exponents (`arXiv:2612.17173`, Cycle #3574)

- **Date:** 2026-12-11
- **Paper:** *Quantum-Battery Readout of Spatial and Dynamical Critical Exponents*, `arXiv:2612.17173` (`Strongly Correlated Electrons (cond-mat.str-el); Statistical Mechanics (cond-mat.stat-mech)`)
- **Contribution:** [#27689 — `contributions/2026-12-11_quantum_battery_critical_exponents/NOTE.md`](../contributions/2026-12-11_quantum_battery_critical_exponents/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30385` | **Verifier SHA-256:** `12d274fc8d2d0cec92590023f1b69d48c69f2ea6d616f93f4e25183bd448ccb8`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_battery_critical_exponents.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumBatteryCriticalExponents.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quantum-battery suites confirming universal z_QB = z readout for quadratic/quartic bands, Fermi-split Q = 2*q_F, and soft-mode scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including low_energy_curvature_speed_relation, fermi_momentum_split_double, and dzyaloshinskii_moriya_skew_anti (ALL_ZERO_BAD)
