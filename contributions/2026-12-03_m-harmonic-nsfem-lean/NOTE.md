# Semi and fully discrete error analysis of nonstandard FEMs for linear m-harmonic parabolic problems: Constructive Lean 4 Zero-Axiom [] Universal Ritz Best-Approximation Quasi-Optimality & Rough-Source Regularity Window

- **Original Paper:** Soumyajit Ghosh, Gopikrishnan Chirappurathu Remesan, [arXiv:2612.01999](https://arxiv.org/abs/2612.01999)
- **Date (UTC):** 2026-12-03T17:03:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c406a3a4900ad4f1`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_m_harmonic_nsfem.py`](src/verify_m_harmonic_nsfem.py), [`lean/MHarmonicNsfem.lean`](lean/MHarmonicNsfem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Soumyajit Ghosh, Gopikrishnan Chirappurathu Remesan ([arXiv:2612.01999](https://arxiv.org/abs/2612.01999), *Semi and fully discrete error analysis of nonstandard FEMs for linear m-harmonic parabolic problems*) prove semi- and fully-discrete convergence for Crouzeix-Raviart, Morley, dG, and C^0-IP schemes with rough sources f in L^2(H^{-s}) (0 <= s <= m).

## Our Verified Contribution

1. **Zero-Axiom [] Universal Ritz Best-Approximation Quasi-Optimality & Rough-Source Regularity Window (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rough-Source Window & Quasi-Optimality Audit (Python `0/0/0`, `c406a3a4900ad4f1`):** exact-Q/integer verification.
