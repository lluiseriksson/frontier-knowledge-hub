# Molecular Anisotropy and Electron-Momentum Distributions from Randomly Oriented Molecules: Constructive Lean 4 Universal EMD Multipole Decomposition proving total momentum-density weight `tot = iso + aniso` with nonzero anisotropic harmonic weight `1 <= aniso` satisfies `iso < tot` and `tot - iso = aniso`.

- **Original Paper:** Hiroyuki Yamase, [arXiv:2611.37393](https://arxiv.org/abs/2611.37393)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c2c276d239ae7924`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mol_aniso_emd.py`](src/verify_mol_aniso_emd.py), [`lean/MolAnisoEmd.lean`](lean/MolAnisoEmd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hiroyuki Yamase ([arXiv:2611.37393](https://arxiv.org/abs/2611.37393), *Molecular Anisotropy and Electron-Momentum Distributions from Randomly Oriented Molecules*) study Molecular Anisotropy and Electron-Momentum Distributions from Randomly Oriented Molecules.

## Our Verified Contribution

1. **Universal EMD Multipole Decomposition proving total momentum-density weight `tot = iso + aniso` with nonzero anisotropic harmonic weight `1 <= aniso` satisfies `iso < tot` and `tot - iso = aniso`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Molecular Electron-Momentum-Distribution Isotropic/Anisotropic Partition) (Python `0/0/0`, `c2c276d239ae7924`):** exact-Q/integer verification.
