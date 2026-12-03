# Dislocations as Sources of Dissipation in Lattice-Biased Systems: Constructive Lean 4 Universal Loop-Affinity Detailed-Balance Equivalence (2*(g·b) = 0 <-> g·b = 0), Odd Antisymmetry & Neutral-Dipole Cancellation + Zero-Axiom [] Kernel

- **Original Paper:** Alvan Hunt, [arXiv:2612.03589](https://arxiv.org/abs/2612.03589)
- **Date (UTC):** 2026-12-03T15:43:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f2071d68beeaaf65`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_dislocation_dissipation.py`](src/verify_dislocation_dissipation.py), [`lean/DislocationDissipation.lean`](lean/DislocationDissipation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alvan Hunt ([arXiv:2612.03589](https://arxiv.org/abs/2612.03589), *Dislocations as Sources of Dissipation in Lattice-Biased Stochastic Systems*) proves an edge dislocation breaks detailed balance whenever hopping bias g has a component along Burgers vector b, with loop affinity 2*(g . b) and electrostatic entropy production for neutral dislocation pairs.

## Our Verified Contribution

1. **Universal Edge-Dislocation Loop-Affinity & Neutral-Dipole Cancellation Theorem (`aff g b = 0 <-> g·b = 0`, `aff g (-b) = -aff g b`, `aff g b + aff g (-b) = 0`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact detailed-balance condition and dipole neutrality.
2. **Exact-Q 2D Bias/Burgers Affinity & Neutral-Pair Audit (Python `0/0/0`):** checks nonzero affinity, orthogonal zero affinity, and exact dipole sum `0`.
