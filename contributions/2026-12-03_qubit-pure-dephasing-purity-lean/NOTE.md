# Single-Qubit Superconducting Circuits under 1/f & RTN Noise: Constructive Lean 4 Universal Pure-Dephasing Purity Drop 2c^2(D^2-g^2)>=0, Universal Bloch-Purity Identity & Zero-Axiom [] Decoherence Kernel

- **Original Paper:** Yinjia Chen, Qiang Shi, [arXiv:2612.03743](https://arxiv.org/abs/2612.03743)
- **Date (UTC):** 2026-12-03T12:59:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b7195e87c1e153f3`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_qubit_pure_dephasing_purity.py`](src/verify_qubit_pure_dephasing_purity.py), [`lean/QubitPureDephasingPurity.lean`](lean/QubitPureDephasingPurity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yinjia Chen and Qiang Shi ([arXiv:2612.03743](https://arxiv.org/abs/2612.03743), *Hierarchical Equations of Motion for Single-Qubit Fixed and Randomized Superconducting Circuits under Composite 1/f and Random Telegraph Noise*) analyze non-Markovian decoherence in superconducting qubits via HEOM.

## Our Verified Contribution

1. **Universal Pure-Dephasing Purity Drop `2*c^2*(D^2 - g^2) >= 0` (`0 <= g <= D`), Universal Bloch-Vector Purity Identity `2*Tr(rho^2) = 1 + |r|^2` & Zero-Axiom `[]` Pure-Dephasing Decoherence Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact purity contraction under pure dephasing.
2. **Single-Qubit Composite Dephasing Coherence Decay & Bloch Radius Contraction Audit (Python `0/0/0`):** certifies exact rational density-matrix evolution.
