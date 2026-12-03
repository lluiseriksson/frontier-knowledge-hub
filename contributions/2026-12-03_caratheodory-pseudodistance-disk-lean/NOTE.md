# On the Carathéodory Topology: Constructive Lean 4 Universal Pseudo-Hyperbolic Identity (D^2 - zw)^2 - D^2(z-w)^2 = (D^2 - z^2)(D^2 - w^2), Strict Open-Disk Bound rho < 1 & Zero-Axiom [] Schwarz-Pick Kernel

- **Original Paper:** Sudip Dolai, [arXiv:2612.04266](https://arxiv.org/abs/2612.04266)
- **Date (UTC):** 2026-12-03T11:43:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`68306c5442dee0ba`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_caratheodory_pseudodistance_disk.py`](src/verify_caratheodory_pseudodistance_disk.py), [`lean/CaratheodoryPseudodistanceDisk.lean`](lean/CaratheodoryPseudodistanceDisk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sudip Dolai ([arXiv:2612.04266](https://arxiv.org/abs/2612.04266), *On the Carathéodory topology*) establishes general sufficient conditions on complex manifolds for the Carathéodory pseudodistance topology to match the manifold topology.

## Our Verified Contribution

1. **Universal Cleared Carathéodory / Pseudo-Hyperbolic Disk Identity `(D^2 - z*w)^2 - D^2*(z - w)^2 = (D^2 - z^2)*(D^2 - w^2)`, Universal Strict Open-Disk Bound `rho(z, w)^2 < 1` & Zero-Axiom `[]` Möbius/Schwarz-Pick Contraction Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively why the Carathéodory pseudodistance is strictly bounded below `1` on the open disk.
2. **49-Pair Pseudo-Hyperbolic Identity, Möbius Automorphism Invariance & Schwarz-Pick Contraction `f(z) = z^2` Audit (Python `0/0/0`):** certifies exact rational hyperbolic contractions.
