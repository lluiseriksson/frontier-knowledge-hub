# Sweep #1126 — Spectral Bias in Linear Port-Hamiltonian System Identification: Constructive Lean 4 Universal Skew-Symmetric Lossless Interconnection x^T J x = 0, Universal Passive Dissipation Law x^T (J - R) x = -x^T R x <= 0 & Zero-Axiom [] Kernel (`arXiv:2612.03655`)

- **Date (UTC):** 2026-12-03T14:18:24Z
- **Original author(s):** Achraf El Messaoudi, Karim Cherifi, Yann Le Gorrec, Yongxin Wu ([arXiv:2612.03655](https://arxiv.org/abs/2612.03655))
- **Contribution:** `contributions/2026-12-03_port-hamiltonian-spectral-lean` (#1084)
- **Verification:** Python `0/0/0` (`c71866173025226a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Port-Hamiltonian `x^T J x = 0` & Passive Dissipation `x^T (J - R) x <= 0` (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact passivity.
  - **Exact-Q Port-Hamiltonian Balance Audit (`0/0/0`):** confirms exact lossless interconnection and dissipation.
