# A scalable dense silicon qubit architecture with logical operations: Constructive Lean 4 Universal Surface-Code Qubit Budget proving total physical silicon spin qubits `qTot` in a dense logical patch partitioned into data qubits `qDat` and syndrome-extraction ancilla qubits `1 <= qAnc` (`qDat + qAnc = qTot`) satisfies `qDat < qTot` and `qTot - qDat = qAnc`.

- **Original Paper:** Masahiro Tadokoro, Tetsuo Kodera, [arXiv:2611.33590](https://arxiv.org/abs/2611.33590)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7329c967aab587b1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dense_si_logq.py`](src/verify_dense_si_logq.py), [`lean/DenseSiLogq.lean`](lean/DenseSiLogq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Masahiro Tadokoro, Tetsuo Kodera ([arXiv:2611.33590](https://arxiv.org/abs/2611.33590), *A scalable dense silicon qubit architecture with logical operations*) study A scalable dense silicon qubit architecture with logical operations.

## Our Verified Contribution

1. **Universal Surface-Code Qubit Budget proving total physical silicon spin qubits `qTot` in a dense logical patch partitioned into data qubits `qDat` and syndrome-extraction ancilla qubits `1 <= qAnc` (`qDat + qAnc = qTot`) satisfies `qDat < qTot` and `qTot - qDat = qAnc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Scalable Dense Silicon Logical-Qubit Data-vs-Ancilla Physical-Qubit Partition) (Python `0/0/0`, `7329c967aab587b1`):** exact-Q/integer verification.
