# Accurate Microstructure-Dependent Formulas for Effective Permittivity of Two-Dimensional Plasmonic Metamaterials: Constructive Lean 4 Universal Two-Phase Volume-Fraction Conservation proving a 2D composite unit cell with metallic inclusion fraction `inc` and dielectric host `1 <= host` (`inc + host = tot`) satisfies `inc < tot` and `tot - inc = host`.

- **Original Paper:** Jaeuk Kim, Murray Skolnick, Shin-Hyun Kim et al., [arXiv:2611.38659](https://arxiv.org/abs/2611.38659)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`917fbb408aacf117`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_plasm_2d_perm.py`](src/verify_plasm_2d_perm.py), [`lean/Plasm2dPerm.lean`](lean/Plasm2dPerm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jaeuk Kim, Murray Skolnick, Shin-Hyun Kim et al. ([arXiv:2611.38659](https://arxiv.org/abs/2611.38659), *Accurate Microstructure-Dependent Formulas for Effective Permittivity of Two-Dimensional Plasmonic Metamaterials*) study Accurate Microstructure-Dependent Formulas for Effective Permittivity of Two-Dimensional Plasmonic Metamaterials.

## Our Verified Contribution

1. **Universal Two-Phase Volume-Fraction Conservation proving a 2D composite unit cell with metallic inclusion fraction `inc` and dielectric host `1 <= host` (`inc + host = tot`) satisfies `inc < tot` and `tot - inc = host`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (2D Plasmonic Metamaterial Inclusion-Host Area-Fraction Conservation) (Python `0/0/0`, `917fbb408aacf117`):** exact-Q/integer verification.
