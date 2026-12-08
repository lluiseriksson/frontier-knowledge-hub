# Decay of pressure fluctuations in the hard sphere collision integral (`arXiv:2612.11553`)

- **Cycle:** `#1988` | **Contrib:** `#18499` | **Sweep:** `#19995`
- **Opportunity ID:** `OPP-2026-12-08-20025`
- **Domain:** `Kinetic Theory & Statistical Mechanics (cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_hard_sphere_pressure_decay.py`](./verify_hard_sphere_pressure_decay.py) — `CHECKS=10`, `OVERALL: ALL PASS`, `CERT_SHA256=08dbe172d88c2c0a05fcd7650d088067147329bfc45b14f8cb67b1c0edb5c9d1`
- **Lean 4.36.0 Module:** [`lean/HardSpherePressureDecay.lean`](./lean/HardSpherePressureDecay.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Certifies binary hard-sphere kinetic transfer ||v'||^2 - ||v||^2 = (n.(v+w))(n.(w-v)), momentum/energy balance, and 5/6 fluctuation damping.

- Verified 10 exact-Q unit-sphere normal collisions, Boltzmann pairwise mean conservation sum_i C_i[p]=0, and variance damping <= 0
- Formalized 20 Init-only Lean 4.36.0 theorems including collision_momentum_conserved, pairColl_dissipation_form, and kinetic_jump_identity (ALL_ZERO_BAD)
