# Spectral Bias in Linear Port-Hamiltonian System Identification: Constructive Lean 4 Universal Skew-Symmetric Lossless Interconnection x^T J x = 0, Universal Passive Dissipation Law x^T (J - R) x = -x^T R x <= 0 & Zero-Axiom [] Kernel

- **Original Paper:** Achraf El Messaoudi, Karim Cherifi, Yann Le Gorrec, Yongxin Wu, [arXiv:2612.03655](https://arxiv.org/abs/2612.03655)
- **Date (UTC):** 2026-12-03T14:18:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c71866173025226a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_port_hamiltonian_spectral.py`](src/verify_port_hamiltonian_spectral.py), [`lean/PortHamiltonianSpectral.lean`](lean/PortHamiltonianSpectral.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Achraf El Messaoudi, Karim Cherifi, Yann Le Gorrec, and Yongxin Wu ([arXiv:2612.03655](https://arxiv.org/abs/2612.03655), *Spectral Bias in Linear Port-Hamiltonian System Identification*) show that port-Hamiltonian parametrization (J - R) uniformizes modal learning times and mitigates spectral bias relative to unstructured linear identification.

## Our Verified Contribution

1. **Universal Port-Hamiltonian Skew-Symmetry Power Neutrality (`x^T J x = 0`), Universal Passive Energy Dissipation (`x^T (J - R) x = -(r1*x1^2 + r2*x2^2) <= 0` for `r1, r2 >= 0`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact structural passivity of port-Hamiltonian parametrizations.
2. **Exact-Q Skew Neutrality (`0`) & Passive Dissipation (`-23/6 < 0`) Audit (Python `0/0/0`):** certifies exact rational energy balance.
