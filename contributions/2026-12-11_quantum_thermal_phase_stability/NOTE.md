# Provably stable quantum thermal phases of matter (`arXiv:2612.17294`)

- **Cycle:** `#3490` | **Contrib:** `#27245` | **Sweep:** `#30396`
- **Opportunity ID:** `OPP-2026-12-11-30301`
- **Domain:** `Quantum Physics (quant-ph); Statistical Mechanics (cond-mat.stat-mech); Mathematical Physics (math-ph)`
- **Python Verifier (`-W error`):** [`verify_quantum_thermal_phase_stability.py`](./verify_quantum_thermal_phase_stability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=52201e456d62593c104f29c262882447253afe2e572eba722241561648c6eadd`
- **Lean 4.36.0 Module:** [`QuantumThermalPhaseStability.lean`](./QuantumThermalPhaseStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies stabilizer quantum thermal phase stability conditions under nonzero temperature and weak local Hamiltonian perturbations (4D toric code and qLDPC codes), spacetime path-integral cluster expansion telescoping, and free-energy analyticity / passive-memory barrier bounds.

- Verified 3 exact-Q stabilizer cluster-expansion suites confirming telescoping bounds, Ursell combinatorics, and Peierls passive-memory barrier persistence
- Formalized 20 Init-only Lean 4.36.0 theorems including cluster_telescoping_degree_three, neighborhood_geo_le_power_two, and passive_memory_barrier_height_pos (ALL_ZERO_BAD)
