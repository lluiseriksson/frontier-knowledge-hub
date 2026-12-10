# Sweep #25225 — QNSat: A Discrete-Event Simulator for Satellite Quantum Networks with Orbital Dynamics and a Full Classical Network Stack (`arXiv:2612.09938`, Cycle #2769)

- **Date:** 2026-12-09
- **Paper:** *QNSat: A Discrete-Event Simulator for Satellite Quantum Networks with Orbital Dynamics and a Full Classical Network Stack*, `arXiv:2612.09938` (`Quantum Networking & Architecture, Satellite Entanglement QNSat (cs.NI)`)
- **Contribution:** [#22789 — `contributions/2026-12-09_satellite_quantum_network_qnsat/NOTE.md`](../contributions/2026-12-09_satellite_quantum_network_qnsat/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25130` | **Verifier SHA-256:** `5e5f15313bedd1f68406f69a4ab492d0c1a9b55c31f05fb5ddb6535ae685e7fd`
- **Verification:** **CLEAN PASS** — `python -W error verify_qnsat_quantum_network.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SatelliteQuantumQNSat.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over N=1..4 multiplexed link probabilities, holding-time bottleneck capacities, and Werner swapping fidelity shrinkage
- Formalized 20 Init-only Lean 4.36.0 theorems including holdTimeNum_ge_d2, holdTimeNum_le_tauTo, and wernerSwap4_monotone (ALL_ZERO_BAD)
