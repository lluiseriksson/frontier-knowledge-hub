# Sweep #3588 — Benchmarking sample-based Krylov quantum diagonalization for Hubbard models on near-term superconducting quantum computers: Constructive Lean 4 Universal Krylov subspace variational improvement proving `eGS <= eKrylov < eInit` on `Int` certifies non-negative ground-state error (`0 <= eKrylov - eGS`) strictly tighter than initial reference error (`eKrylov - eGS < eInit - eGS`) (`arXiv:2612.00460`)

- **Date (UTC):** 2026-12-04T07:17:30Z
- **Original author(s):** Matthew Bruenning, Amarnath Chakraborty, Pontus Laurell ([arXiv:2612.00460](https://arxiv.org/abs/2612.00460))
- **Contribution:** `contributions/2026-12-04_skqd-hubbard-bench-lean` (#3487)
- **Verification:** Python `0/0/0` (`e209b62aec0ec594`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Krylov subspace variational improvement proving `eGS <= eKrylov < eInit` on `Int` certifies non-negative ground-state error (`0 <= eKrylov - eGS`) strictly tighter than initial reference error (`eKrylov - eGS < eInit - eGS`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Sample-Based Krylov Hubbard Diagonalization Variational-Error Reduction) (`0/0/0`):** exact arithmetic audit (`e209b62aec0ec594`).
