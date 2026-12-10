# Sweep #27824 — Universality and classification of heat conduction equations (`arXiv:2612.08938`, Cycle #3143)

- **Date:** 2026-12-10
- **Paper:** *Universality and classification of heat conduction equations*, `arXiv:2612.08938` (`Statistical Mechanics (cond-mat.stat-mech; cond-mat.other)`)
- **Contribution:** [#25033 — `contributions/2026-12-10_heat_conduction_entropy/NOTE.md`](../contributions/2026-12-10_heat_conduction_entropy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27729` | **Verifier SHA-256:** `cf9be079611b032d8e69da97486714b7c5d9427abbfd9d84cfc737c3da6ff59c`
- **Verification:** **CLEAN PASS** — `python -W error verify_heat_conduction_entropy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HeatConductionEntropy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q thermodynamic GENERIC suites confirming SPD non-equilibrium entropy deficit, 3x3 Onsager quadratic positivity, and stationary flux cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including specific_heat_pos, onsager_symmetry_exchange, and cattaneo_vernotte_relaxation (ALL_ZERO_BAD)
