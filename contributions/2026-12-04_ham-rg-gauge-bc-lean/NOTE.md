# Hamiltonian Renormalization Group and Boundary Conditions in Gauge Theories: Constructive Lean 4 Universal Bulk-Boundary Hamiltonian Split proving total gauge-theory Hamiltonian scale `hTot` decomposed into bulk kinetic/magnetic energy `hBlk` and RG-running boundary term `1 <= hBdy` (`hBlk + hBdy = hTot`) satisfies `hBlk < hTot` and `hTot - hBlk = hBdy`.

- **Original Paper:** J. Gamboa, [arXiv:2611.38031](https://arxiv.org/abs/2611.38031)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9ddfd007f4f0bfbd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ham_rg_gauge_bc.py`](src/verify_ham_rg_gauge_bc.py), [`lean/HamRgGaugeBc.lean`](lean/HamRgGaugeBc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

J. Gamboa ([arXiv:2611.38031](https://arxiv.org/abs/2611.38031), *Hamiltonian Renormalization Group and Boundary Conditions in Gauge Theories*) study Hamiltonian Renormalization Group and Boundary Conditions in Gauge Theories.

## Our Verified Contribution

1. **Universal Bulk-Boundary Hamiltonian Split proving total gauge-theory Hamiltonian scale `hTot` decomposed into bulk kinetic/magnetic energy `hBlk` and RG-running boundary term `1 <= hBdy` (`hBlk + hBdy = hTot`) satisfies `hBlk < hTot` and `hTot - hBlk = hBdy`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hamiltonian-RG Gauge-Theory Bulk-Hamiltonian vs Boundary-Condition Energy Split) (Python `0/0/0`, `9ddfd007f4f0bfbd`):** exact-Q/integer verification.
