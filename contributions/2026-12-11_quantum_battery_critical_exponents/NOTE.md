# Quantum-Battery Readout of Spatial and Dynamical Critical Exponents (`arXiv:2612.17173`)

- **Cycle:** `#3574` | **Contrib:** `#27689` | **Sweep:** `#30925`
- **Opportunity ID:** `OPP-2026-12-11-30385`
- **Domain:** `Strongly Correlated Electrons (cond-mat.str-el); Statistical Mechanics (cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_quantum_battery_critical_exponents.py`](./verify_quantum_battery_critical_exponents.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=12d274fc8d2d0cec92590023f1b69d48c69f2ea6d616f93f4e25183bd448ccb8`
- **Lean 4.36.0 Module:** [`QuantumBatteryCriticalExponents.lean`](./QuantumBatteryCriticalExponents.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies DNPT quantum-battery critical exponent readout (eq:emratio, eq:S1_low_energy, eq:S1_Q): universal drift-slope ratio z_QB = A_N / A_infty = z canceling conversion factors at z in {2, 4}, exact dispersion relation 2*c = h_c*u, and beta_bar = 1/2 incommensurability.

- Verified 3 exact-Q quantum-battery suites confirming universal z_QB = z readout for quadratic/quartic bands, Fermi-split Q = 2*q_F, and soft-mode scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including low_energy_curvature_speed_relation, fermi_momentum_split_double, and dzyaloshinskii_moriya_skew_anti (ALL_ZERO_BAD)
