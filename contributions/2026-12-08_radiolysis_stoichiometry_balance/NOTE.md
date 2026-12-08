# The Manchester Inhomogeneous Radiation Chemistry by Linear Expansions (MIRaCLE) Toolkit: From Homogeneous Water Radiolysis to Processes Involving Immersed Surfaces (`arXiv:2612.11334`)

- **Cycle:** `#2176` | **Contrib:** `#18842` | **Sweep:** `#20628`
- **Opportunity ID:** `OPP-2026-12-08-20658`
- **Domain:** `Water Radiolysis Kinetics & Surface Chemistry (physics.chem-ph)`
- **Python Verifier (`-W error`):** [`verify_radiolysis_stoichiometry_balance.py`](./verify_radiolysis_stoichiometry_balance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c44d038d2dfe0b9d010d7072aebd0a56c5ff93e44ec2c051a32ce61585d42c61`
- **Lean 4.36.0 Module:** [`lean/RadiolysisStoichiometryBalance.lean`](./lean/RadiolysisStoichiometryBalance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact H/O atom conservation across water radical recombination and immersed metal interface H-atom yield invariance f + (1 - f) = 1.

- Verified 3 exact-Q radiolytic recombination stoichiometry channels, surface yield splits, and dose-rate source positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including metalHydYield_conserved, radDoseNum_mono_dose, and atomDelta_balanced (ALL_ZERO_BAD)
