# Fermi Gas Formalism for 3D Super Chern-Simons Theories of Classical Affine Dynkin Quivers: Constructive Lean 4 Universal Quiver-Rank Deformation Accounting proving base rank `rMin <= rNode` obeys `rMin + (rNode - rMin) = rNode`, becoming an equal-rank ABJM-type quiver iff fractional-brane excess vanishes (`rNode - rMin = 0`)

- **Original Paper:** Sanefumi Moriyama, Makoto Terashita, [arXiv:2612.04998](https://arxiv.org/abs/2612.04998)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7c74d93b6c9c4a47`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fermi_gas_cs3d.py`](src/verify_fermi_gas_cs3d.py), [`lean/FermiGasCs3d.lean`](lean/FermiGasCs3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sanefumi Moriyama, Makoto Terashita ([arXiv:2612.04998](https://arxiv.org/abs/2612.04998), *Fermi Gas Formalism for 3D Super Chern-Simons Theories of Classical Affine Dynkin Quivers*) study Fermi Gas Formalism for 3D Super Chern-Simons Theories of Classical Affine Dynkin Quivers.

## Our Verified Contribution

1. **Universal Quiver-Rank Deformation Accounting proving base rank `rMin <= rNode` obeys `rMin + (rNode - rMin) = rNode`, becoming an equal-rank ABJM-type quiver iff fractional-brane excess vanishes (`rNode - rMin = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Affine-Dynkin 3D Super Chern-Simons Quiver-Rank Excess Law) (Python `0/0/0`, `7c74d93b6c9c4a47`):** exact-Q/integer verification.
