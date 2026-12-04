# Magnetic field deformation and seismology of coronal rain in 2.5D MHD simulations of coronal arcades: Constructive Lean 4 Universal MHD-equilibrium pressure conservation proving decomposing total arcade pressure `pTot = pMag + pTh` into magnetic and thermal parts preserves exact thermal complement `pTot - pMag = pTh` and low-beta magnetic dominance `pTh < pMag <-> 2 * pTh < pTot`

- **Original Paper:** Gabriele Sano, Gabriele Cozzo, Paolo Pagano, Antonino Petralia, Fabio Reale, [arXiv:2612.02113](https://arxiv.org/abs/2612.02113)
- **Date (UTC):** 2026-12-04T07:16:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c68783c905b8bcfd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_coronal_rain_mhd.py`](src/verify_coronal_rain_mhd.py), [`lean/CoronalRainMhd.lean`](lean/CoronalRainMhd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gabriele Sano, Gabriele Cozzo, Paolo Pagano, Antonino Petralia, Fabio Reale ([arXiv:2612.02113](https://arxiv.org/abs/2612.02113), *Magnetic field deformation and seismology of coronal rain in 2.5D MHD simulations of coronal arcades*) study Magnetic field deformation and seismology of coronal rain in 2.5D MHD simulations of coronal arcades.

## Our Verified Contribution

1. **Universal MHD-equilibrium pressure conservation proving decomposing total arcade pressure `pTot = pMag + pTh` into magnetic and thermal parts preserves exact thermal complement `pTot - pMag = pTh` and low-beta magnetic dominance `pTh < pMag <-> 2 * pTh < pTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Solar Coronal-Rain 2.5D MHD Magnetic-Plus-Thermal Pressure Conservation) (Python `0/0/0`, `c68783c905b8bcfd`):** exact-Q/integer verification.
