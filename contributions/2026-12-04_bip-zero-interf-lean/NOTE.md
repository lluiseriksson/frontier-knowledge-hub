# Graphical Rules for Zero-energy Quantum-Interference Patterns in Bipartite Lattices: Constructive Lean 4 Universal Lieb-Sublattice Imbalance proving a bipartite graph with A-sublattice size `nA` strictly exceeding B-sublattice size `1 <= nB` (`nB < nA`) enforces at least `nA - nB` zero-energy modes with `1 ≤ nA - nB`, `nA - nB < nA`, and `(nA - nB) + nB = nA`.

- **Original Paper:** Xinhao Fan, Shunbo Hu, Jingzhe Chen, [arXiv:2611.33630](https://arxiv.org/abs/2611.33630)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`697a00061cca9fb8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bip_zero_interf.py`](src/verify_bip_zero_interf.py), [`lean/BipZeroInterf.lean`](lean/BipZeroInterf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinhao Fan, Shunbo Hu, Jingzhe Chen ([arXiv:2611.33630](https://arxiv.org/abs/2611.33630), *Graphical Rules for Zero-energy Quantum-Interference Patterns in Bipartite Lattices*) study Graphical Rules for Zero-energy Quantum-Interference Patterns in Bipartite Lattices.

## Our Verified Contribution

1. **Universal Lieb-Sublattice Imbalance proving a bipartite graph with A-sublattice size `nA` strictly exceeding B-sublattice size `1 <= nB` (`nB < nA`) enforces at least `nA - nB` zero-energy modes with `1 ≤ nA - nB`, `nA - nB < nA`, and `(nA - nB) + nB = nA`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bipartite-Lattice Sublattice-Imbalance Zero-Energy Mode Lower Bound) (Python `0/0/0`, `697a00061cca9fb8`):** exact-Q/integer verification.
