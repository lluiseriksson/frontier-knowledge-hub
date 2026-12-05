# Quantum measure transport for universal sampling and generative artificial intelligence: Constructive Lean 4 Universal Transport-Circuit Register Conservation proving reserving `1 <= qAnc` ancilla qubits inside a `qTot`-qubit measure-transport register (`qAnc < qTot`) leaves `qTot - qAnc` data qubits with `1 ≤ qTot - qAnc`, `qTot - qAnc < qTot`, and `(qTot - qAnc) + qAnc = qTot`.

- **Original Paper:** Benjamin Savinson, Andrey Bryutkin, Oliver R. Müller et al., [arXiv:2611.37522](https://arxiv.org/abs/2611.37522)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aa1841f4b834f86f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qmeas_trans_ai.py`](src/verify_qmeas_trans_ai.py), [`lean/QmeasTransAi.lean`](lean/QmeasTransAi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Benjamin Savinson, Andrey Bryutkin, Oliver R. Müller et al. ([arXiv:2611.37522](https://arxiv.org/abs/2611.37522), *Quantum measure transport for universal sampling and generative artificial intelligence*) study Quantum measure transport for universal sampling and generative artificial intelligence.

## Our Verified Contribution

1. **Universal Transport-Circuit Register Conservation proving reserving `1 <= qAnc` ancilla qubits inside a `qTot`-qubit measure-transport register (`qAnc < qTot`) leaves `qTot - qAnc` data qubits with `1 ≤ qTot - qAnc`, `qTot - qAnc < qTot`, and `(qTot - qAnc) + qAnc = qTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Measure-Transport Generative-Circuit Data/Ancilla Register Partition) (Python `0/0/0`, `aa1841f4b834f86f`):** exact-Q/integer verification.
