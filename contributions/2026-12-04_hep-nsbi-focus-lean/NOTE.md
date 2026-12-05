# Exploring the interplay between focused tests and neural simulation-based inference in particle physics: Constructive Lean 4 Universal POI-Nuisance Dimension Split proving decomposing a collider model into `1 <= dPOI` parameters of interest and `1 <= dNuis` nuisance parameters strictly lowers focused-test dimension `dPOI < dPOI + dNuis` with exact complement `(dPOI + dNuis) - dPOI = dNuis`.

- **Original Paper:** Chandramauli Agrawal, Saranya Samik Ghosh, Aishik Ghosh, [arXiv:2612.05582](https://arxiv.org/abs/2612.05582)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cd7ea904221ee671`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hep_nsbi_focus.py`](src/verify_hep_nsbi_focus.py), [`lean/HepNsbiFocus.lean`](lean/HepNsbiFocus.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chandramauli Agrawal, Saranya Samik Ghosh, Aishik Ghosh ([arXiv:2612.05582](https://arxiv.org/abs/2612.05582), *Exploring the interplay between focused tests and neural simulation-based inference in particle physics*) study Exploring the interplay between focused tests and neural simulation-based inference in particle physics.

## Our Verified Contribution

1. **Universal POI-Nuisance Dimension Split proving decomposing a collider model into `1 <= dPOI` parameters of interest and `1 <= dNuis` nuisance parameters strictly lowers focused-test dimension `dPOI < dPOI + dNuis` with exact complement `(dPOI + dNuis) - dPOI = dNuis`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HEP Neural Simulation-Based Inference Parameter-Space Partition) (Python `0/0/0`, `cd7ea904221ee671`):** exact-Q/integer verification.
