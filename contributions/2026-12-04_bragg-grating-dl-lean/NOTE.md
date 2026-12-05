# Synthesis of Integrated Bragg Gratings via Deep Learning: Constructive Lean 4 Universal Grating-Length Monotonicity proving increasing Bragg period count `n1 < n2` at positive pitch `1 <= lam` strictly extends device length `n1 * lam < n2 * lam` by exact increment `(n2 - n1) * lam`

- **Original Paper:** José Ángel Praena, Guillermo Gil, Fernando Caballero, Luis Merino, Alejandro Carballar, [arXiv:2612.05209](https://arxiv.org/abs/2612.05209)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ce20d754ec5c1d9a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bragg_grating_dl.py`](src/verify_bragg_grating_dl.py), [`lean/BraggGratingDl.lean`](lean/BraggGratingDl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

José Ángel Praena, Guillermo Gil, Fernando Caballero, Luis Merino, Alejandro Carballar ([arXiv:2612.05209](https://arxiv.org/abs/2612.05209), *Synthesis of Integrated Bragg Gratings via Deep Learning*) study Synthesis of Integrated Bragg Gratings via Deep Learning.

## Our Verified Contribution

1. **Universal Grating-Length Monotonicity proving increasing Bragg period count `n1 < n2` at positive pitch `1 <= lam` strictly extends device length `n1 * lam < n2 * lam` by exact increment `(n2 - n1) * lam` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Integrated Bragg Grating Period-Multiplicity Length Law) (Python `0/0/0`, `ce20d754ec5c1d9a`):** exact-Q/integer verification.
