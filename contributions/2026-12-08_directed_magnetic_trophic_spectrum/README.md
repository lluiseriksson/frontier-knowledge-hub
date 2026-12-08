# Cycle #2106 — Normalized Magnetic Laplacian & Trophic Incoherence (`arXiv:2612.11515`)

- **Paper:** Rocker D'Antonio, Dimitrios Michael Manias, *Measuring Directed Documentation Structure with Normalized Magnetic Spectra*, [`arXiv:2612.11515`](https://arxiv.org/abs/2612.11515) (`cs.SI`, `cs.IR`, `cs.SE`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_directed_magnetic_trophic_spectrum.py`](./verify_directed_magnetic_trophic_spectrum.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/DirectedMagneticTrophicSpectrum.lean`](./lean/DirectedMagneticTrophicSpectrum.lean)

## Verified Core Results
1. **Symmetrized Weight Conservation (`eq:link-phase`, `03-evaluation-design.tex`):** Exact check on $W = \frac{1}{2}(A + A^{\mathsf{T}})$, degree sum conservation $2\sum_i d_i = \sum_{i,j} (A_{ij} + A_{ji})$, and $W_{ij} = W_{ji}$.
2. **Trophic Incoherence Nonnegativity & Gauge Invariance (`eq:trophic`):** Exact rational checks on $F_0(h) = \frac{\sum A_{ij}(h_j - h_i - 1)^2}{\sum A_{ij}} \ge 0$, global shift invariance $F_0(h + c\mathbf{1}) = F_0(h)$, and exact vanishing $F_0 = 0$ on layered DAGs!
