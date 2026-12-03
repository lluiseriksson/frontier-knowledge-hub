# Quantum Step Recursion (Complexity Classes & Structural Separations): Constructive Lean 4 Shrinking-Register Cumulative Dimension, Serial-Doubling 2^d > d^2 Separation & Zero-Axiom [] 1-Query Quantum Parity Kernel

- **Original Paper:** Kirill Osipov, [arXiv:2611.36680](https://arxiv.org/abs/2611.36680)
- **Date (UTC):** 2026-12-03T07:03:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b463afb91d1a6039`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_quantum_step_recursion.py`](src/verify_quantum_step_recursion.py), [`lean/QuantumStepRecursion.lean`](lean/QuantumStepRecursion.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kirill Osipov ([arXiv:2611.36680](https://arxiv.org/abs/2611.36680), *Quantum Step Recursion: Complexity Classes, Exact Spectra, and Structural Separations*) develops quantum extensions of Step Recursion characterizing polynomial quantum time (with a sharp parity threshold), bounded-error quantum space via serial doubling, and BQP/FBQP via shrinking-register recursion.

## Our Verified Contribution

1. **Universal Shrinking-Register Cumulative Dimension `2^n - 1`, Exponential `2^d > d^2` Serial-Doubling Separation & Zero-Axiom `[]` 1-Query Parity Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal shrinking-register cumulative Hilbert-space dimension `sum_{k=0}^{n-1} 2^k + 1 = 2^n`; (b) universal exponential separation `2^d > d^2` for ALL descent depths `d >= 5`; and (c) **ZERO-AXIOM `[]`** exact verification of the 1-query quantum parity circuit across all 4 inputs `(a, b) in {0,1}^2`.
2. **Exact Rational 2-Qubit Hadamard / Bernstein-Vazirani & Depth-Separation Audit (Python `0/0/0`):** Verifies `H_2^2 = I_4`, 4/4 exact 1-query parity recovery, 4/4 2-qubit Bernstein-Vazirani linear parities, and shrinking/doubling laws for `n = 1..16`, `d = 5..20`.
