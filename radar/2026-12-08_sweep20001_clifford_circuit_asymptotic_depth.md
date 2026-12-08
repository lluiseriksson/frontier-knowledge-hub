# Sweep #20001 — The worst-case depth of Clifford circuits is asymptotically 4n/log_2 n (`arXiv:2612.11583`, Cycle #1994)

- **Date:** 2026-12-08
- **Paper:** *The worst-case depth of Clifford circuits is asymptotically 4n/log_2 n*, `arXiv:2612.11583` (`Quantum Circuit Complexity & Stabilizer Algebra (quant-ph)`)
- **Contribution:** [#18505 — `contributions/2026-12-08_clifford_circuit_asymptotic_depth/NOTE.md`](../contributions/2026-12-08_clifford_circuit_asymptotic_depth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20031` | **Verifier SHA-256:** `fc07dec4903eb26916e4ba687fa8cd2f8a8e4e78f6a50a424bbbe490101cefec`
- **Verification:** **CLEAN PASS** — `python -W error verify_clifford_circuit_asymptotic_depth.py` -> `CHECKS=21`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CliffordCircuitAsymptoticDepth.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 21 exact-Q/integer Clifford group cardinalities, 3-qubit CNOT/CZ involutions and commutators, and basis-cover ceiling bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including cnot_cz_conjugation_bit, pauliPhaseExp_succ_gap, and basis_cover_ceil_pos (ALL_ZERO_BAD)
