# Bosonized Phases & 2D Lattice Eta Invariant: Constructive Lean 4 Universal Chiral 2x2 Dirac Spectral Pairing (eta = 0), Massive Dirac Phase-Transition Determinant & Zero-Axiom [] Wilson-Dirac Chern Kernel

- **Original Paper:** Okuto Morikawa, Soma Onoda, [arXiv:2612.03852](https://arxiv.org/abs/2612.03852)
- **Date (UTC):** 2026-12-03T10:29:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`31e0993d5587edca`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_lattice_eta_invariant_chiral.py`](src/verify_lattice_eta_invariant_chiral.py), [`lean/LatticeEtaInvariantChiral.lean`](lean/LatticeEtaInvariantChiral.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Okuto Morikawa and Soma Onoda ([arXiv:2612.03852](https://arxiv.org/abs/2612.03852), *Exact bosonized phases as a benchmark for the lattice eta invariant in two dimensions*) benchmark the 2D lattice Atiyah-Patodi-Singer `eta`-invariant against exact bosonized topological phases.

## Our Verified Contribution

1. **Universal Chiral 2x2 Dirac Spectral Pairing (`tr(D) = 0, det(D) = -(a^2+b^2) <= 0 => eta = 0`), Universal Massive Dirac Phase-Transition Factorization `det(m I + k sigma_1) = m^2 - k^2` & Zero-Axiom `[]` 2D Wilson-Dirac Brillouin-Zone Chern/Eta Phases Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively chiral `eta`-vanishing and massive `|m| > |k|` phase jump.
2. **81-Pair Chiral Anticommutation, 100-Pair Massive `eta`-Invariant Transition & 2D Wilson-Dirac Chern `(0, -1, +1, 0)` Audit (Python `0/0/0`):** certifies exact spectral asymmetry across all four mass phases.
