# Sweep #7732 — Perturbative Scalar Møller Scattering Simulation on an Ion-Trap Quantum Computer: Constructive Lean 4 Universal Digital QFT Qubit Budget proving total ion-trap circuit qubits `qTot` partitioned into Fock-state momentum registers `qFld` and Trotter/amplitude-estimation ancilla qubits `1 <= qAnc` (`qFld + qAnc = qTot`) satisfies `qFld < qTot` and `qTot - qFld = qAnc`. (`arXiv:2611.37807`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Herschel A. Chawdhry, Mathieu Pellen ([arXiv:2611.37807](https://arxiv.org/abs/2611.37807))
- **Contribution:** `contributions/2026-12-04_iontrap-moller-lean` (#7464)
- **Verification:** Python `0/0/0` (`ef73892543f3ddf2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Digital QFT Qubit Budget proving total ion-trap circuit qubits `qTot` partitioned into Fock-state momentum registers `qFld` and Trotter/amplitude-estimation ancilla qubits `1 <= qAnc` (`qFld + qAnc = qTot`) satisfies `qFld < qTot` and `qTot - qFld = qAnc`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Trapped-Ion Quantum Scalar Moller-Scattering Field-vs-Ancilla Qubit Split) (`0/0/0`):** exact arithmetic audit (`ef73892543f3ddf2`).
