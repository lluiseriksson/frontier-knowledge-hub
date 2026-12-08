# Friction changes the temperature partition in a liquid with nonreciprocal forces and reveals the memory of interspecies energy exchange (`arXiv:2612.11619`)

- **Cycle:** `#1995` | **Contrib:** `#18506` | **Sweep:** `#20002`
- **Opportunity ID:** `OPP-2026-12-08-20032`
- **Domain:** `Nonequilibrium Statistical Mechanics & Nonreciprocal Media (cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_nonreciprocal_friction_temp_partition.py`](./verify_nonreciprocal_friction_temp_partition.py) — `CHECKS=55`, `OVERALL: ALL PASS`, `CERT_SHA256=b793ef718e1732fde861d4fec5b52039ae9b596bd33103f43adc1ee9b46ee8c5`
- **Lean 4.36.0 Module:** [`lean/NonreciprocalFrictionTempPartition.lean`](./lean/NonreciprocalFrictionTempPartition.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves weighted thermal conservation (1-D)T_A + (1+D)T_B = 2 T_b and exact friction-memory temperature ratio ((1+D)/(1-D))*((1-Dx)/(1+Dx)).

- Verified 55 exact-Q pseudomass ODE steady states, undamped Ivlev limits, overdamped equipartition collapse, and memory saturation curves
- Formalized 20 Init-only Lean 4.36.0 theorems including thermalExcessDiff_exact, weightedTempSum_equipartition, and exchange_fraction_den_pos (ALL_ZERO_BAD)
