# Sweep #26738 — Hidden Multicritical Scaling and Fast-to-Slow Quench Crossover in Antisymmetric Quantum Phase Transitions (`arXiv:2612.09455`, Cycle #2947)

- **Date:** 2026-12-10
- **Paper:** *Hidden Multicritical Scaling and Fast-to-Slow Quench Crossover in Antisymmetric Quantum Phase Transitions*, `arXiv:2612.09455` (`Condensed Matter & Statistical Mechanics (cond-mat.stat-mech)`)
- **Contribution:** [#24092 — `contributions/2026-12-10_antisymmetric_quantum_multicritical/NOTE.md`](../contributions/2026-12-10_antisymmetric_quantum_multicritical/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26643` | **Verifier SHA-256:** `301dd80a3015acaee6f3802d6fba31403c1b2b0c2fa32f69c18735f1c7468c02`
- **Verification:** **CLEAN PASS** — `python -W error verify_antisym_multicritical.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AntisymQuantumMulticritical.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering rational stereographic circle BdG determinants, winding parity crossing separation, and DM cubic dispersion shifts
- Formalized 20 Init-only Lean 4.36.0 theorems including circle_rational_param, bdg_radicand_identity, and radicand_lower_bound_sq (ALL_ZERO_BAD)
