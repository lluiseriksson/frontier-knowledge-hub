# QNSat: A Discrete-Event Simulator for Satellite Quantum Networks with Orbital Dynamics and a Full Classical Network Stack (`arXiv:2612.09938`)

- **Cycle:** `#2769` | **Contrib:** `#22789` | **Sweep:** `#25225`
- **Opportunity ID:** `OPP-2026-12-09-25130`
- **Domain:** `Quantum Networking & Architecture, Satellite Entanglement QNSat (cs.NI)`
- **Python Verifier (`-W error`):** [`verify_qnsat_quantum_network.py`](./verify_qnsat_quantum_network.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5e5f15313bedd1f68406f69a4ab492d0c1a9b55c31f05fb5ddb6535ae685e7fd`
- **Lean 4.36.0 Module:** [`lean/SatelliteQuantumQNSat.lean`](./lean/SatelliteQuantumQNSat.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies multimode success p(t)=1-(1-eta*eta_det)^N, convex holding-time throughput caps ([5/84, 5/12, 5/4]), and Werner swapping fidelity (109/150, 7/12).

- Verified 3 exact-Q suites over N=1..4 multiplexed link probabilities, holding-time bottleneck capacities, and Werner swapping fidelity shrinkage
- Formalized 20 Init-only Lean 4.36.0 theorems including holdTimeNum_ge_d2, holdTimeNum_le_tauTo, and wernerSwap4_monotone (ALL_ZERO_BAD)
