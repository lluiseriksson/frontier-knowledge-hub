# Frontier-orbital initial states in sample-based quantum diagonalization: electron-pair breaking and reference switching in open-shell reduction steps: Constructive Lean 4 Universal Alpha-Beta Electron Pairing Decomposition proving spin-sector occupations `nBeta <= nAlpha` partition total electrons into `nBeta` closed pairs plus `nAlpha - nBeta` unpaired open-shell electrons (`nAlpha + nBeta = 2 * nBeta + (nAlpha - nBeta)`), becoming closed-shell iff `nAlpha = nBeta`.

- **Original Paper:** Doyeol (David)Ahn, [arXiv:2612.05710](https://arxiv.org/abs/2612.05710)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3a05438ef389e872`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sqd_front_orb.py`](src/verify_sqd_front_orb.py), [`lean/SqdFrontOrb.lean`](lean/SqdFrontOrb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Doyeol (David)Ahn ([arXiv:2612.05710](https://arxiv.org/abs/2612.05710), *Frontier-orbital initial states in sample-based quantum diagonalization: electron-pair breaking and reference switching in open-shell reduction steps*) study Frontier-orbital initial states in sample-based quantum diagonalization: electron-pair breaking and reference switching in open-shell reduction steps.

## Our Verified Contribution

1. **Universal Alpha-Beta Electron Pairing Decomposition proving spin-sector occupations `nBeta <= nAlpha` partition total electrons into `nBeta` closed pairs plus `nAlpha - nBeta` unpaired open-shell electrons (`nAlpha + nBeta = 2 * nBeta + (nAlpha - nBeta)`), becoming closed-shell iff `nAlpha = nBeta`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sample-Based Quantum Diagonalization Open-Shell Electron-Pair Partition) (Python `0/0/0`, `3a05438ef389e872`):** exact-Q/integer verification.
