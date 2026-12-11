# Sweep #30396 — Provably stable quantum thermal phases of matter (`arXiv:2612.17294`, Cycle #3490)

- **Date:** 2026-12-11
- **Paper:** *Provably stable quantum thermal phases of matter*, `arXiv:2612.17294` (`Quantum Physics (quant-ph); Statistical Mechanics (cond-mat.stat-mech); Mathematical Physics (math-ph)`)
- **Contribution:** [#27245 — `contributions/2026-12-11_quantum_thermal_phase_stability/NOTE.md`](../contributions/2026-12-11_quantum_thermal_phase_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30301` | **Verifier SHA-256:** `52201e456d62593c104f29c262882447253afe2e572eba722241561648c6eadd`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_thermal_phase_stability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumThermalPhaseStability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q stabilizer cluster-expansion suites confirming telescoping bounds, Ursell combinatorics, and Peierls passive-memory barrier persistence
- Formalized 20 Init-only Lean 4.36.0 theorems including cluster_telescoping_degree_three, neighborhood_geo_le_power_two, and passive_memory_barrier_height_pos (ALL_ZERO_BAD)
