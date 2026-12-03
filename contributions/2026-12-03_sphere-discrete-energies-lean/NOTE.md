# Estimates for Discrete Energies on Spheres of Arbitrary Dimension: Constructive Lean 4 Universal Symmetric Pairwise Energy Doubling & Lower-Bound Certificate (E_ordered = 2*E_unordered >= 6*m) & Zero-Axiom [] Kernel

- **Original Paper:** Tetiana Stepaniuk, [arXiv:2612.02915](https://arxiv.org/abs/2612.02915)
- **Date (UTC):** 2026-12-03T14:18:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`53ffc4b409542ea4`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sphere_discrete_energies.py`](src/verify_sphere_discrete_energies.py), [`lean/SphereDiscreteEnergies.lean`](lean/SphereDiscreteEnergies.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tetiana Stepaniuk ([arXiv:2612.02915](https://arxiv.org/abs/2612.02915), *Estimates for discrete energies on spheres of arbitrary dimension*) derives upper and lower bounds for worst-case integration error and discrete energies on spheres in arbitrary dimension.

## Our Verified Contribution

1. **Universal Symmetric Pairwise Discrete-Energy Doubling & Lower-Bound Theorem (`E_ordered = 2*E_unordered` and `6*m <= E_ordered` on arbitrary symmetric kernels `K : X → X → Int`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact symmetric energy accounting and kernel lower bounding.
2. **Exact-Q 3-Point Spherical Pairwise Energy (`61/6 = 2 * 61/12`) Audit (Python `0/0/0`):** certifies exact doubling.
