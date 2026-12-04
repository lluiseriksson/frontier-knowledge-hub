# High-Resolution and High-Precision CT Reconstruction Using Quantum Annealing under a Limited Qubit Budget: Constructive Lean 4 Universal QUBO CT qubit-budget theorem (`Npix > 0`, `b1 < b2`, `b2 * Npix ≤ Qmax`)

- **Original Paper:** Ao Wang, Yikuang Yuluo, Yujie Liu, Shuangyang Zhong, Shaoyu Wang, Haijun Yu, [arXiv:2612.03117](https://arxiv.org/abs/2612.03117)
- **Date (UTC):** 2026-12-04T02:33:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`06d6c2fbb30940d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qubo_ct_qubits.py`](src/verify_qubo_ct_qubits.py), [`lean/QuboCtQubits.lean`](lean/QuboCtQubits.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ao Wang, Yikuang Yuluo, Yujie Liu, Shuangyang Zhong, Shaoyu Wang, Haijun Yu ([arXiv:2612.03117](https://arxiv.org/abs/2612.03117), *High-Resolution and High-Precision CT Reconstruction Using Quantum Annealing under a Limited Qubit Budget*) study High-Resolution and High-Precision CT Reconstruction Using Quantum Annealing under a Limited Qubit Budget.

## Our Verified Contribution

1. **Universal QUBO CT qubit-budget theorem (`Npix > 0`, `b1 < b2`, `b2 * Npix ≤ Qmax`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum-Annealing CT Reconstruction: Qubit-Budget Bit-Precision Trade-Off) (Python `0/0/0`, `06d6c2fbb30940d2`):** exact-Q/integer verification.
