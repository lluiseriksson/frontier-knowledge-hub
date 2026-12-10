# formal-papers-2026: Chip-Firing on the Lattice of Nonnegative Integer Points (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Inagaki-Khovanova-Luo), [github:google-deepmind/formal-papers-2026/2601.09125](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.09125)
- **Date (UTC):** 2026-12-10T03:36:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8f2a8878c072043b`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_chip_firing_lattice.py`](src/verify_gdm_chip_firing_lattice.py), [`lean/GdmChipFiringLattice.lean`](lean/GdmChipFiringLattice.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.09125](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.09125)) formalizes Inagaki, Khovanova, and Luo's chip-firing stabilization on nonnegative integer lattices in Lean 4.

## Our Verified Contribution

1. **Universal Abelian Sandpile Stabilization Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Chip-Firing Lattice Audit (Python `0/0/0`, `8f2a8878c072043b`):** exact rational/integer audit.
