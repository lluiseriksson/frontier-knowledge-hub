# The worst-case depth of Clifford circuits is asymptotically 4n/log_2 n (`arXiv:2612.11583`)

- **Cycle:** `#1994` | **Contrib:** `#18505` | **Sweep:** `#20001`
- **Opportunity ID:** `OPP-2026-12-08-20031`
- **Domain:** `Quantum Circuit Complexity & Stabilizer Algebra (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_clifford_circuit_asymptotic_depth.py`](./verify_clifford_circuit_asymptotic_depth.py) — `CHECKS=21`, `OVERALL: ALL PASS`, `CERT_SHA256=fc07dec4903eb26916e4ba687fa8cd2f8a8e4e78f6a50a424bbbe490101cefec`
- **Lean 4.36.0 Module:** [`lean/CliffordCircuitAsymptoticDepth.lean`](./lean/CliffordCircuitAsymptoticDepth.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Clifford group order 2^{n^2+2n} prod(4^j-1), GF(2) CNOT/CZ symplectic conjugation CNOT.CZ.CNOT = CZ.CZ, and sigma*lam+sigma*c^2 depth bounds.

- Verified 21 exact-Q/integer Clifford group cardinalities, 3-qubit CNOT/CZ involutions and commutators, and basis-cover ceiling bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including cnot_cz_conjugation_bit, pauliPhaseExp_succ_gap, and basis_cover_ceil_pos (ALL_ZERO_BAD)
