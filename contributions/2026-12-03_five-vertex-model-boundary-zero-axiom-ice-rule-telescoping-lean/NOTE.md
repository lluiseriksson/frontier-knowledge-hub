# Boundary Correlation Functions of the Five-Vertex Model: Zero-Axiom [] Lean 4 Ice-Rule Conservation, Row-Flux Telescoping & Discrete Log-Gas Vandermonde Positivity

- **Original Paper:** Filippo Colomo, Michelangelo Mannatzu, Andrea Maroncelli, Soufiane Oukassi & Andrei G. Pronko, [arXiv:2612.03577](https://arxiv.org/abs/2612.03577)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`372cd1866a462be9`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_five_vertex_boundary_corr.py`](src/verify_five_vertex_boundary_corr.py), [`lean/FiveVertexBoundaryCorr.lean`](lean/FiveVertexBoundaryCorr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Filippo Colomo, Michelangelo Mannatzu, Andrea Maroncelli, Soufiane Oukassi, and Andrei G. Pronko ([arXiv:2612.03577](https://arxiv.org/abs/2612.03577), *Boundary correlation functions of the five-vertex model*) define one-point boundary correlation functions for the five-vertex model on a rectangular domain with scalar-product boundary conditions and derive multiple-contour-integral and discrete log-gas representations.

## Our Verified Contribution

1. **Zero-Axiom `[]` Five-Vertex Ice-Rule Certification, Exact Row-Flux Telescoping & Discrete Log-Gas Vandermonde Positivity (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** exact verification of all 5 allowed five-vertex states (`L + B = R + T`, non-crossing exclusion of `(1, 1, 1, 1)`); (b) inductive row-flux telescoping for ANY lattice row of length `n`: `L(0) + sum_{c < n} B(c) = L(n) + sum_{c < n} T(c)`; and (c) exact 3-particle discrete log-gas Vandermonde squared positivity `((x2 - x1)*(x3 - x1)*(x3 - x2))^2 > 0` for `x1 < x2 < x3`.
2. **Exact Backtracking 5-Vertex Enumeration & 1-Point Boundary Correlation Audit (Python `0/0/0`):** Exhaustively enumerates `3x3`, `4x4`, and `3x4` scalar-product 5-vertex lattices (`Z = 8`, exact 1-point boundary turn distribution `[0, 2, 4, 2]`, probability sum `= 1`) plus `35` log-gas Vandermonde triples.
