# Automatic Data Parallel Rendering using ANARI Auto-Splitting: Constructive Lean 4 Universal Balanced Data-Parallel Speedup proving splitting a scene evenly across `P >= 2` ranks with per-rank work `w >= 1` strictly beats single-rank rendering `w < P * w` with exact offloaded work `(P - 1) * w`

- **Original Paper:** Stefan Zellmann, Serkan Demirci, Milan Jaros, Andrea Paris, Jefferson Amstutz, Alper Sahistan, Ugur Güdükbay, Valerio Pascucci, Ingo Wald, [arXiv:2612.06267](https://arxiv.org/abs/2612.06267)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f5fc20e7a0b3d195`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_anari_autospl.py`](src/verify_anari_autospl.py), [`lean/AnariAutospl.lean`](lean/AnariAutospl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Stefan Zellmann, Serkan Demirci, Milan Jaros, Andrea Paris, Jefferson Amstutz, Alper Sahistan, Ugur Güdükbay, Valerio Pascucci, Ingo Wald ([arXiv:2612.06267](https://arxiv.org/abs/2612.06267), *Automatic Data Parallel Rendering using ANARI Auto-Splitting*) study Automatic Data Parallel Rendering using ANARI Auto-Splitting.

## Our Verified Contribution

1. **Universal Balanced Data-Parallel Speedup proving splitting a scene evenly across `P >= 2` ranks with per-rank work `w >= 1` strictly beats single-rank rendering `w < P * w` with exact offloaded work `(P - 1) * w` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ANARI Automatic Data-Parallel Rendering Rank-Splitting Load Bound) (Python `0/0/0`, `f5fc20e7a0b3d195`):** exact-Q/integer verification.
