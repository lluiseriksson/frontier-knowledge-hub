# Accurate PIC Simulation of Ion Optics using p-Adaptation on Tetrahedral Meshes: Constructive Lean 4 Universal p-Adaptive Tetrahedral Mesh Split proving partitioning `tot` tetrahedra into low-order `pLow` and refined high-order beam-region cells `1 <= pHi` (`pLow + pHi = tot`) satisfies `pLow < tot` and `tot - pLow = pHi`.

- **Original Paper:** Kim-Sophie Ellenberger, Tobias Ott, Lasse Voigt et al., [arXiv:2611.37576](https://arxiv.org/abs/2611.37576)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fe0f50ecf659aa1f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pic_tet_padapt.py`](src/verify_pic_tet_padapt.py), [`lean/PicTetPadapt.lean`](lean/PicTetPadapt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kim-Sophie Ellenberger, Tobias Ott, Lasse Voigt et al. ([arXiv:2611.37576](https://arxiv.org/abs/2611.37576), *Accurate PIC Simulation of Ion Optics using p-Adaptation on Tetrahedral Meshes*) study Accurate PIC Simulation of Ion Optics using p-Adaptation on Tetrahedral Meshes.

## Our Verified Contribution

1. **Universal p-Adaptive Tetrahedral Mesh Split proving partitioning `tot` tetrahedra into low-order `pLow` and refined high-order beam-region cells `1 <= pHi` (`pLow + pHi = tot`) satisfies `pLow < tot` and `tot - pLow = pHi`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ion-Optics Tetrahedral p-Adaptive PIC Mesh-Element Partition Identity) (Python `0/0/0`, `fe0f50ecf659aa1f`):** exact-Q/integer verification.
