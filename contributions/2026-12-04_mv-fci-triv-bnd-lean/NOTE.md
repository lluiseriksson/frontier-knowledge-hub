# Mixed-valence fractional Chern insulators and fractionalized Fermi liquid in a topologically trivial band: Constructive Lean 4 Universal Mixed-Valence Conservation proving total electron filling `nTot` partitioned into localized spin-moment electrons `nLoc` and itinerant fractionalized carriers `1 <= nItin` (`nLoc + nItin = nTot`) satisfies `nLoc < nTot` and `nTot - nLoc = nItin`.

- **Original Paper:** Boran Zhou, Ya-Hui Zhang, [arXiv:2611.37958](https://arxiv.org/abs/2611.37958)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`663f824a9a1b3732`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mv_fci_triv_bnd.py`](src/verify_mv_fci_triv_bnd.py), [`lean/MvFciTrivBnd.lean`](lean/MvFciTrivBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Boran Zhou, Ya-Hui Zhang ([arXiv:2611.37958](https://arxiv.org/abs/2611.37958), *Mixed-valence fractional Chern insulators and fractionalized Fermi liquid in a topologically trivial band*) study Mixed-valence fractional Chern insulators and fractionalized Fermi liquid in a topologically trivial band.

## Our Verified Contribution

1. **Universal Mixed-Valence Conservation proving total electron filling `nTot` partitioned into localized spin-moment electrons `nLoc` and itinerant fractionalized carriers `1 <= nItin` (`nLoc + nItin = nTot`) satisfies `nLoc < nTot` and `nTot - nLoc = nItin`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mixed-Valence Fractional Chern Insulator Localized-vs-Itinerant Electron Split) (Python `0/0/0`, `663f824a9a1b3732`):** exact-Q/integer verification.
