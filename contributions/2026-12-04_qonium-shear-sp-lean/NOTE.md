# Quarkonium spin alignment in sheared quark-gluon plasma: Constructive Lean 4 Universal Spin-Density Trace Split proving vector quarkonium helicity density trace `pTot` partitioned into unpolarized baseline `pUnp` and shear-induced `rho_00` tensor polarization `1 <= pSh` (`pUnp < pSh`, `pUnp + pSh = pTot`) yields positive shift `pSh - pUnp` satisfying `pSh - pUnp < pTot` and `(pSh - pUnp) + 2 * pUnp = pTot`.

- **Original Paper:** Peiwei Yu, Shu Lin, [arXiv:2611.39481](https://arxiv.org/abs/2611.39481)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`03e9ad96f94ed6b6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qonium_shear_sp.py`](src/verify_qonium_shear_sp.py), [`lean/QoniumShearSp.lean`](lean/QoniumShearSp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peiwei Yu, Shu Lin ([arXiv:2611.39481](https://arxiv.org/abs/2611.39481), *Quarkonium spin alignment in sheared quark-gluon plasma*) study Quarkonium spin alignment in sheared quark-gluon plasma.

## Our Verified Contribution

1. **Universal Spin-Density Trace Split proving vector quarkonium helicity density trace `pTot` partitioned into unpolarized baseline `pUnp` and shear-induced `rho_00` tensor polarization `1 <= pSh` (`pUnp < pSh`, `pUnp + pSh = pTot`) yields positive shift `pSh - pUnp` satisfying `pSh - pUnp < pTot` and `(pSh - pUnp) + 2 * pUnp = pTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sheared Quark-Gluon Plasma Quarkonium Spin-Alignment Unpolarized-vs-Tensor Deviation) (Python `0/0/0`, `03e9ad96f94ed6b6`):** exact-Q/integer verification.
