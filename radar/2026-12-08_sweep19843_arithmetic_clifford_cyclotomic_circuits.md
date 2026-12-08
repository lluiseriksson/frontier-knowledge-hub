# Sweep #19843 — An Arithmetic Characterization of Clifford-Cyclotomic Circuits (`arXiv:2612.11384`, Cycle #1836)

- **Date:** 2026-12-08
- **Paper:** *An Arithmetic Characterization of Clifford-Cyclotomic Circuits*, `arXiv:2612.11384` (`Quantum Computing & Algebraic Number Theory (quant-ph)`)
- **Contribution:** [#18347 — `contributions/2026-12-08_arithmetic_clifford_cyclotomic_circuits/NOTE.md`](../contributions/2026-12-08_arithmetic_clifford_cyclotomic_circuits/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19873` | **Verifier SHA-256:** `03f5c965137f3f0568004f6aca48d319e91bfe62f535bc8accde8e4779c6d378`
- **Verification:** **CLEAN PASS** — `python -W error verify_arithmetic_clifford_cyclotomic_circuits.py` -> `CHECKS=81`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ArithmeticCliffordCyclotomicCircuits.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact cyclotomic determinant orders 2^{max(k+1-n,0)} and 2 p^{max(k-n,0)} divisibility across prime rings R_{p^k}, flat Householder involutions, and one-qubit exceptions
- Formalized 20 Init-only Lean 4.36.0 theorems for determinant subgroup order anti-monotonicity in wire count n, unit norm product closure, and floor collapse k <= n (ALL_ZERO_BAD)
