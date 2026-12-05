# Sweep #7358 — Quantum impurity solver for DFT+DMFT: real-frequency spectral function of Fe-heme on a trapped-ion quantum processor: Constructive Lean 4 Universal Impurity-Bath Qubit Conservation proving total trapped-ion qubits `qTot` partitioned into Fe-3d impurity spin-orbitals `qImp` and discrete DMFT bath orbitals `1 <= qBath` (`qImp + qBath = qTot`) satisfies `qImp < qTot` and `qTot - qImp = qBath`. (`arXiv:2611.36816`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Juan W. Pedersen, Evgeny Plekhanov, Kazuhiro Seki et al. ([arXiv:2611.36816](https://arxiv.org/abs/2611.36816))
- **Contribution:** `contributions/2026-12-04_feheme-dmft-ion-lean` (#7096)
- **Verification:** Python `0/0/0` (`af265411824c0497`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Impurity-Bath Qubit Conservation proving total trapped-ion qubits `qTot` partitioned into Fe-3d impurity spin-orbitals `qImp` and discrete DMFT bath orbitals `1 <= qBath` (`qImp + qBath = qTot`) satisfies `qImp < qTot` and `qTot - qImp = qBath`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Trapped-Ion DFT+DMFT Fe-Heme Quantum-Impurity Qubit-Register Partition) (`0/0/0`):** exact arithmetic audit (`af265411824c0497`).
