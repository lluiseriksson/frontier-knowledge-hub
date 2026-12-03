# Disentanglement in Disordered Spin Chains Under Single-Site Measurements: Constructive Lean 4 Universal 2-Qubit Schmidt Purity Bounds 1/2 <= Tr(rho_A^2) <= 1, Strict Projective Disentanglement Gain & Zero-Axiom [] Heisenberg Trace Kernel

- **Original Paper:** Lan Mi, Madhumita Sarkar, Ralph Jason Costales, Sougato Bose, Roopayan Ghosh, [arXiv:2612.04256](https://arxiv.org/abs/2612.04256)
- **Date (UTC):** 2026-12-03T11:43:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7aa17b5ab0d94fe0`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_spin_chain_measurement_disentanglement.py`](src/verify_spin_chain_measurement_disentanglement.py), [`lean/SpinChainMeasurementDisentanglement.lean`](lean/SpinChainMeasurementDisentanglement.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lan Mi, Madhumita Sarkar, Ralph Jason Costales, Sougato Bose, and Roopayan Ghosh ([arXiv:2612.04256](https://arxiv.org/abs/2612.04256), *Disentanglement speed in disordered spin chains under single-site measurements*) study disentanglement dynamics of disordered Heisenberg spin chains under repeated local single-site projective measurements.

## Our Verified Contribution

1. **Universal 2-Qubit Schmidt Purity Bounds `1/2 <= Tr(rho_A^2) <= 1` (`2P - D^2 = (2p - D)^2 >= 0` & `D^2 - P = 2p(D - p) >= 0`), Universal Strict Purity Gain Under Single-Site Projective Collapse (`0 < 2p(D - p)`) & Zero-Axiom `[]` 2-Site Heisenberg Trace/Disentanglement Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact entanglement purity bounds and projective collapse gain.
2. **Schmidt Purity Grid, Bell-to-Product Purity Jump `1/2 -> 1` & 2-Site Heisenberg `Singlet (-3) / Triplet (+1)` Spectrum Audit (Python `0/0/0`):** certifies exact rational trace invariants `Tr(H) = 0`, `Tr(H^2) = 12`.
