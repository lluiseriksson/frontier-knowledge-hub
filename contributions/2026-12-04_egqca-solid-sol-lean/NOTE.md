# EGQCA Code: automated high-throughput thermodynamic modeling of solid solutions: Constructive Lean 4 Universal Cluster-Symmetry Reduction proving symmetry-inequivalent alloy clusters `1 <= cIneq` strictly fewer than full combinatorial cluster enumerations `cFull` (`cIneq < cFull`) eliminates `cFull - cIneq` redundant DFT runs with `1 ≤ cFull - cIneq`, `cFull - cIneq < cFull`, and `(cFull - cIneq) + cIneq = cFull`.

- **Original Paper:** Dominik Spath, Luka Wibmer, Kieran Bozier et al., [arXiv:2611.34551](https://arxiv.org/abs/2611.34551)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f4ced10bab91ea2e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_egqca_solid_sol.py`](src/verify_egqca_solid_sol.py), [`lean/EgqcaSolidSol.lean`](lean/EgqcaSolidSol.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dominik Spath, Luka Wibmer, Kieran Bozier et al. ([arXiv:2611.34551](https://arxiv.org/abs/2611.34551), *EGQCA Code: automated high-throughput thermodynamic modeling of solid solutions*) study EGQCA Code: automated high-throughput thermodynamic modeling of solid solutions.

## Our Verified Contribution

1. **Universal Cluster-Symmetry Reduction proving symmetry-inequivalent alloy clusters `1 <= cIneq` strictly fewer than full combinatorial cluster enumerations `cFull` (`cIneq < cFull`) eliminates `cFull - cIneq` redundant DFT runs with `1 ≤ cFull - cIneq`, `cFull - cIneq < cFull`, and `(cFull - cIneq) + cIneq = cFull`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EGQCA Generalized-Quasichemical Solid-Solution Symmetry-Reduction Bound) (Python `0/0/0`, `f4ced10bab91ea2e`):** exact-Q/integer verification.
