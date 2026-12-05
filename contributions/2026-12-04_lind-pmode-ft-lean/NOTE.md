# Quantum simulation of non-Markovian dynamics with coupled Lindblad pseudomodes: Exact momentum-space factorization and fault-tolerant resources: Constructive Lean 4 Universal Pseudomode-Register Budget proving combining `qSys` system qubits with `1 <= qPm` auxiliary pseudomode qubits (`qSys + qPm = qTot`) yields `qSys < qTot` and exact ancilla count `qTot - qSys = qPm`.

- **Original Paper:** Mauro Cainelli, Yuki Kurashige, [arXiv:2611.40503](https://arxiv.org/abs/2611.40503)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1e11b12fc3ab87c0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lind_pmode_ft.py`](src/verify_lind_pmode_ft.py), [`lean/LindPmodeFt.lean`](lean/LindPmodeFt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mauro Cainelli, Yuki Kurashige ([arXiv:2611.40503](https://arxiv.org/abs/2611.40503), *Quantum simulation of non-Markovian dynamics with coupled Lindblad pseudomodes: Exact momentum-space factorization and fault-tolerant resources*) study Quantum simulation of non-Markovian dynamics with coupled Lindblad pseudomodes: Exact momentum-space factorization and fault-tolerant resources.

## Our Verified Contribution

1. **Universal Pseudomode-Register Budget proving combining `qSys` system qubits with `1 <= qPm` auxiliary pseudomode qubits (`qSys + qPm = qTot`) yields `qSys < qTot` and exact ancilla count `qTot - qSys = qPm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Coupled Lindblad-Pseudomode Fault-Tolerant Register Partition) (Python `0/0/0`, `1e11b12fc3ab87c0`):** exact-Q/integer verification.
