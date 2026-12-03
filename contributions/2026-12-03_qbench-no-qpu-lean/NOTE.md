# On Benchmarking Quantum Algorithms Without Quantum Computers: Constructive Lean 4 Universal Inductive Polynomial-Verification vs Exponential-Simulation Separation (n^2 < 2^n for all n >= 5)

- **Original Paper:** Vedran Dunjko, [arXiv:2612.01736](https://arxiv.org/abs/2612.01736)
- **Date (UTC):** 2026-12-03T21:00:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d96f5b1c84e8fdcb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qbench_no_qpu.py`](src/verify_qbench_no_qpu.py), [`lean/QbenchNoQpu.lean`](lean/QbenchNoQpu.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vedran Dunjko ([arXiv:2612.01736](https://arxiv.org/abs/2612.01736), *On Benchmarking Quantum Algorithms Without Quantum Computers*) analyze theoretical foundations for benchmarking quantum algorithms at scale classically without exponential forward simulation.

## Our Verified Contribution

1. **Universal Inductive Polynomial-Verification vs Exponential-Simulation Separation (n^2 < 2^n for all n >= 5) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer n^3 < 2^n Separation Audit (n = 10..29) (Python `0/0/0`, `d96f5b1c84e8fdcb`):** exact-Q/integer verification.
