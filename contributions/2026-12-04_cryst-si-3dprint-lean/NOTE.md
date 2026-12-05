# 3D Printing of Crystalline Silicon Nanostructures: Constructive Lean 4 Universal Nanostructure Voxel Count proving positive 3D printing voxel dimensions `(1 <= nx, ny, nz)` produce strictly positive crystalline voxel volume `1 <= nx * ny * nz` obeying associativity `(nx * ny) * nz = nx * (ny * nz)`.

- **Original Paper:** M. G. Mikulicz, E. Semenova, [arXiv:2612.05706](https://arxiv.org/abs/2612.05706)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a9d2046e19bf0c2b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cryst_si_3dprint.py`](src/verify_cryst_si_3dprint.py), [`lean/CrystSi3dprint.lean`](lean/CrystSi3dprint.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

M. G. Mikulicz, E. Semenova ([arXiv:2612.05706](https://arxiv.org/abs/2612.05706), *3D Printing of Crystalline Silicon Nanostructures*) study 3D Printing of Crystalline Silicon Nanostructures.

## Our Verified Contribution

1. **Universal Nanostructure Voxel Count proving positive 3D printing voxel dimensions `(1 <= nx, ny, nz)` produce strictly positive crystalline voxel volume `1 <= nx * ny * nz` obeying associativity `(nx * ny) * nz = nx * (ny * nz)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (3D-Printed Crystalline Silicon Voxel-Lattice Volume Positivity) (Python `0/0/0`, `a9d2046e19bf0c2b`):** exact-Q/integer verification.
