# Sweep #7511 — A scalable dense silicon qubit architecture with logical operations: Constructive Lean 4 Universal Surface-Code Qubit Budget proving total physical silicon spin qubits `qTot` in a dense logical patch partitioned into data qubits `qDat` and syndrome-extraction ancilla qubits `1 <= qAnc` (`qDat + qAnc = qTot`) satisfies `qDat < qTot` and `qTot - qDat = qAnc`. (`arXiv:2611.33590`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Masahiro Tadokoro, Tetsuo Kodera ([arXiv:2611.33590](https://arxiv.org/abs/2611.33590))
- **Contribution:** `contributions/2026-12-04_dense-si-logq-lean` (#7243)
- **Verification:** Python `0/0/0` (`7329c967aab587b1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Surface-Code Qubit Budget proving total physical silicon spin qubits `qTot` in a dense logical patch partitioned into data qubits `qDat` and syndrome-extraction ancilla qubits `1 <= qAnc` (`qDat + qAnc = qTot`) satisfies `qDat < qTot` and `qTot - qDat = qAnc`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Scalable Dense Silicon Logical-Qubit Data-vs-Ancilla Physical-Qubit Partition) (`0/0/0`):** exact arithmetic audit (`7329c967aab587b1`).
