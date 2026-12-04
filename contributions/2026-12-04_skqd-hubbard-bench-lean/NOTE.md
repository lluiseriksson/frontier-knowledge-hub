# Benchmarking sample-based Krylov quantum diagonalization for Hubbard models on near-term superconducting quantum computers: Constructive Lean 4 Universal Krylov subspace variational improvement proving `eGS <= eKrylov < eInit` on `Int` certifies non-negative ground-state error (`0 <= eKrylov - eGS`) strictly tighter than initial reference error (`eKrylov - eGS < eInit - eGS`)

- **Original Paper:** Matthew Bruenning, Amarnath Chakraborty, Pontus Laurell, [arXiv:2612.00460](https://arxiv.org/abs/2612.00460)
- **Date (UTC):** 2026-12-04T07:17:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e209b62aec0ec594`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_skqd_hubbard_bench.py`](src/verify_skqd_hubbard_bench.py), [`lean/SkqdHubbardBench.lean`](lean/SkqdHubbardBench.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matthew Bruenning, Amarnath Chakraborty, Pontus Laurell ([arXiv:2612.00460](https://arxiv.org/abs/2612.00460), *Benchmarking sample-based Krylov quantum diagonalization for Hubbard models on near-term superconducting quantum computers*) study Benchmarking sample-based Krylov quantum diagonalization for Hubbard models on near-term superconducting quantum computers.

## Our Verified Contribution

1. **Universal Krylov subspace variational improvement proving `eGS <= eKrylov < eInit` on `Int` certifies non-negative ground-state error (`0 <= eKrylov - eGS`) strictly tighter than initial reference error (`eKrylov - eGS < eInit - eGS`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sample-Based Krylov Hubbard Diagonalization Variational-Error Reduction) (Python `0/0/0`, `e209b62aec0ec594`):** exact-Q/integer verification.
