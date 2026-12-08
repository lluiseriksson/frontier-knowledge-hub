# Cycle #2004 — Exciton–Trion Three-Level Lindblad Optical Bloch Invariants (`arXiv:2612.11638`)

- **Paper:** Aidan Roeters-Van Lennep, Ortwin Hess, *Fingerprints of local-fields in the two-dimensional four-wave mixing spectra of exciton-trion systems*, [`arXiv:2612.11638`](https://arxiv.org/abs/2612.11638) (`cond-mat.mes-hall`).
- **Verification scripts:**
  - Zero-float exact rational/complex verifier: [`verify_exciton_trion_four_wave_mixing.py`](./verify_exciton_trion_four_wave_mixing.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/ExcitonTrionFourWaveMixing.lean`](./lean/ExcitonTrionFourWaveMixing.lean)

## Verified Core Results
1. **Optical Bloch Trace Conservation & Hermitian Coherence Conjugation (`eq:hamiltonian`–`eq:polarisation`):** In the V-type ground-exciton-trion basis $\{|0\rangle, |1\rangle, |2\rangle\}$, the Hadamard–Lindblad master equation preserves trace $\dot{n}_0 + \dot{n}_1 + \dot{n}_2 = 0$, population simplex $n_0 + n_1 + n_2 = 1$, and exact Hermitian conjugation $-\mathrm{i}[H, \rho]^\dagger = -\mathrm{i}[H, \rho]$ under local-field detuning shifts.
2. **Hadamard Decoherence Matrix Symmetry & Cauchy Coherence Bound:** Symmetric dephasing $\Gamma_{ij} = \Gamma_{ji}$ enforces $\beta_{01}, \beta_{02}, \beta_{12} \ge \frac{1}{2}(\Gamma_i + \Gamma_j) \ge 0$ and positivity checks $|p_{01}|^2 \le n_0 n_1$, $|p_{02}|^2 \le n_0 n_2$.
