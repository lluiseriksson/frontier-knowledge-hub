# An Arithmetic Characterization of Clifford-Cyclotomic Circuits (`arXiv:2612.11384`)

- **Cycle:** `#1836` | **Contrib:** `#18347` | **Sweep:** `#19843`
- **Opportunity ID:** `OPP-2026-12-08-19873`
- **Domain:** `Quantum Computing & Algebraic Number Theory (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_arithmetic_clifford_cyclotomic_circuits.py`](./verify_arithmetic_clifford_cyclotomic_circuits.py) — `CHECKS=81`, `OVERALL: ALL PASS`, `CERT_SHA256=03f5c965137f3f0568004f6aca48d319e91bfe62f535bc8accde8e4779c6d378`
- **Lean 4.36.0 Module:** [`lean/ArithmeticCliffordCyclotomicCircuits.lean`](./lean/ArithmeticCliffordCyclotomicCircuits.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Determines exact ancilla-free Clifford+T_{p,k} unitary groups via determinant root-of-unity subgroups Delta_{p,k,n} and one-qubit order-{8,16} ancilla drop exceptions.

- Verified exact cyclotomic determinant orders 2^{max(k+1-n,0)} and 2 p^{max(k-n,0)} divisibility across prime rings R_{p^k}, flat Householder involutions, and one-qubit exceptions
- Formalized 20 Init-only Lean 4.36.0 theorems for determinant subgroup order anti-monotonicity in wire count n, unit norm product closure, and floor collapse k <= n (ALL_ZERO_BAD)
