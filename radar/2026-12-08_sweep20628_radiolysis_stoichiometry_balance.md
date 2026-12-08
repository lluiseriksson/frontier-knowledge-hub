# Sweep #20628 — The Manchester Inhomogeneous Radiation Chemistry by Linear Expansions (MIRaCLE) Toolkit: From Homogeneous Water Radiolysis to Processes Involving Immersed Surfaces (`arXiv:2612.11334`, Cycle #2176)

- **Date:** 2026-12-08
- **Paper:** *The Manchester Inhomogeneous Radiation Chemistry by Linear Expansions (MIRaCLE) Toolkit: From Homogeneous Water Radiolysis to Processes Involving Immersed Surfaces*, `arXiv:2612.11334` (`Water Radiolysis Kinetics & Surface Chemistry (physics.chem-ph)`)
- **Contribution:** [#18842 — `contributions/2026-12-08_radiolysis_stoichiometry_balance/NOTE.md`](../contributions/2026-12-08_radiolysis_stoichiometry_balance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20658` | **Verifier SHA-256:** `c44d038d2dfe0b9d010d7072aebd0a56c5ff93e44ec2c051a32ce61585d42c61`
- **Verification:** **CLEAN PASS** — `python -W error verify_radiolysis_stoichiometry_balance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RadiolysisStoichiometryBalance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q radiolytic recombination stoichiometry channels, surface yield splits, and dose-rate source positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including metalHydYield_conserved, radDoseNum_mono_dose, and atomDelta_balanced (ALL_ZERO_BAD)
