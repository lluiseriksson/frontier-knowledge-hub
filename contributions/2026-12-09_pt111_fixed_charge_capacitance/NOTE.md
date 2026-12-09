# Ensemble-dependent interfacial capacitance of Pt(111) from fixed-charge atomistic simulations (`arXiv:2612.10576`)

- **Cycle:** `#2534` | **Contrib:** `#21424` | **Sweep:** `#23655`
- **Opportunity ID:** `OPP-2026-12-09-23560`
- **Domain:** `Electrochemical Interfacial Capacitance & Fixed-Charge Thermodynamics (cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_pt111_fixed_charge_capacitance.py`](./verify_pt111_fixed_charge_capacitance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=19cc4cb0d5d8ffe4adb2768ad21edc9e21f41f3bf9e8abd3098703df25c9a8df`
- **Lean 4.36.0 Module:** [`lean/Pt111FixedChargeCapacitance.lean`](./lean/Pt111FixedChargeCapacitance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact midpoint integration E(q2)-E(q1) = (q2-q1)*(phi(q1)+phi(q2))/2, positive differential capacitance, and charging work q^2/(2C).

- Verified 3 exact-Q parabolic fixed-charge potential differences, inverse capacitance positivity, and charging work checks
- Formalized 20 Init-only Lean 4.36.0 theorems including quadratic_midpoint_energy_identity, instant_phi_diff, and inv_cap_pos (ALL_ZERO_BAD)
