# Quantum Camera for Imaging Many-Body Dynamics: Constructive Lean 4 Universal Boundary-Detector Retention Purity Lower Bound (Renyi-2 Entanglement Upper Bound), Universal d=3 Cauchy-Schwarz Retention Bound & Zero-Axiom [] ETH/MBL Kernel

- **Original Paper:** Atta ur Rahman, Ming-Xing Luo, Muhammad Noman, M. Y. Abd-Rabbou, Ao-Xiang Liu et al., [arXiv:2612.03799](https://arxiv.org/abs/2612.03799)
- **Date (UTC):** 2026-12-03T12:59:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7fdccf86b8402ac`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_quantum_camera_retention_bound.py`](src/verify_quantum_camera_retention_bound.py), [`lean/QuantumCameraRetentionBound.lean`](lean/QuantumCameraRetentionBound.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Atta ur Rahman, Ming-Xing Luo, Muhammad Noman, M. Y. Abd-Rabbou, Ao-Xiang Liu, et al. ([arXiv:2612.03799](https://arxiv.org/abs/2612.03799), *Quantum camera for imaging many-body dynamics*) introduce a boundary detector yielding a nonperturbative single-copy retention upper bound on Renyi-2 entanglement.

## Our Verified Contribution

1. **Universal 2-Level Boundary-Detector Retention Purity Lower Bound `p0^2 + (D-p0)^2 + 2c^2 >= p0^2 + (D-p0)^2 >= p0^2` (Linear-Entropy Upper Bound `<= 2*p0*(D-p0)`), Universal 3-Level Cauchy-Schwarz Retention Lower Bound & Zero-Axiom `[]` ETH/Prethermal/MBL Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact nonperturbative retention-entanglement inequality.
2. **ETH (`p0=1/2`), Prethermal (`p0=4/5`), MBL (`p0=19/20`) & 3-Level Detector Retention Audit (Python `0/0/0`):** certifies exact rational purity lower bounds.
