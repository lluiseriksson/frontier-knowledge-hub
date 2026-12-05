# Perturbative Scalar Møller Scattering Simulation on an Ion-Trap Quantum Computer: Constructive Lean 4 Universal Digital QFT Qubit Budget proving total ion-trap circuit qubits `qTot` partitioned into Fock-state momentum registers `qFld` and Trotter/amplitude-estimation ancilla qubits `1 <= qAnc` (`qFld + qAnc = qTot`) satisfies `qFld < qTot` and `qTot - qFld = qAnc`.

- **Original Paper:** Herschel A. Chawdhry, Mathieu Pellen, [arXiv:2611.37807](https://arxiv.org/abs/2611.37807)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ef73892543f3ddf2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_iontrap_moller.py`](src/verify_iontrap_moller.py), [`lean/IontrapMoller.lean`](lean/IontrapMoller.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Herschel A. Chawdhry, Mathieu Pellen ([arXiv:2611.37807](https://arxiv.org/abs/2611.37807), *Perturbative Scalar Møller Scattering Simulation on an Ion-Trap Quantum Computer*) study Perturbative Scalar Møller Scattering Simulation on an Ion-Trap Quantum Computer.

## Our Verified Contribution

1. **Universal Digital QFT Qubit Budget proving total ion-trap circuit qubits `qTot` partitioned into Fock-state momentum registers `qFld` and Trotter/amplitude-estimation ancilla qubits `1 <= qAnc` (`qFld + qAnc = qTot`) satisfies `qFld < qTot` and `qTot - qFld = qAnc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Trapped-Ion Quantum Scalar Moller-Scattering Field-vs-Ancilla Qubit Split) (Python `0/0/0`, `ef73892543f3ddf2`):** exact-Q/integer verification.
