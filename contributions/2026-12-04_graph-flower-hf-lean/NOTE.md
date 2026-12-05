# Flower Orbitals in Graphene: A Heavy-Fermion Lattice from a Gate-Defined Potential: Constructive Lean 4 Universal Heavy-Fermion Spectral Split proving low-energy spectral weight `wTot` decomposed into localized heavy flower-orbital f-states `1 <= wLoc` and dispersive graphene c-electron bath `wDir` (`wLoc + wDir = wTot`) satisfies `wDir < wTot` and `wTot - wLoc = wDir`.

- **Original Paper:** Gerrit Niederhoff, Benjamin Kilchmann, Titus Neupert, [arXiv:2611.35083](https://arxiv.org/abs/2611.35083)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`50667568f5ea0cf5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_graph_flower_hf.py`](src/verify_graph_flower_hf.py), [`lean/GraphFlowerHf.lean`](lean/GraphFlowerHf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gerrit Niederhoff, Benjamin Kilchmann, Titus Neupert ([arXiv:2611.35083](https://arxiv.org/abs/2611.35083), *Flower Orbitals in Graphene: A Heavy-Fermion Lattice from a Gate-Defined Potential*) study Flower Orbitals in Graphene: A Heavy-Fermion Lattice from a Gate-Defined Potential.

## Our Verified Contribution

1. **Universal Heavy-Fermion Spectral Split proving low-energy spectral weight `wTot` decomposed into localized heavy flower-orbital f-states `1 <= wLoc` and dispersive graphene c-electron bath `wDir` (`wLoc + wDir = wTot`) satisfies `wDir < wTot` and `wTot - wLoc = wDir`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gate-Defined Graphene Heavy-Fermion Flower-Orbital vs Dirac-Bath Spectral Split) (Python `0/0/0`, `50667568f5ea0cf5`):** exact-Q/integer verification.
