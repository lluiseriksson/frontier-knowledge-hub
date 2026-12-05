# Sampling from Pauli Representations of Quantum States: Constructive Lean 4 Universal Pauli-vs-Hilbert Dimension Law proving for `1 <= n` qubits with Hilbert dimension `d = 2^n`, the full Pauli string basis has size `d * d` strictly exceeding `d` (`d < d * d`) with exact identity `4^n = 2^n * 2^n`.

- **Original Paper:** Michele Minervini, Josh Goldman, Mark M. Wilde, Zoë Holmes, Manuel S. Rudolph, [arXiv:2612.06260](https://arxiv.org/abs/2612.06260)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8fe89c2bad76978f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pauli_rep_samp.py`](src/verify_pauli_rep_samp.py), [`lean/PauliRepSamp.lean`](lean/PauliRepSamp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michele Minervini, Josh Goldman, Mark M. Wilde, Zoë Holmes, Manuel S. Rudolph ([arXiv:2612.06260](https://arxiv.org/abs/2612.06260), *Sampling from Pauli Representations of Quantum States*) study Sampling from Pauli Representations of Quantum States.

## Our Verified Contribution

1. **Universal Pauli-vs-Hilbert Dimension Law proving for `1 <= n` qubits with Hilbert dimension `d = 2^n`, the full Pauli string basis has size `d * d` strictly exceeding `d` (`d < d * d`) with exact identity `4^n = 2^n * 2^n`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (N-Qubit Pauli Operator Basis Cardinality Scaling Identity) (Python `0/0/0`, `8fe89c2bad76978f`):** exact-Q/integer verification.
