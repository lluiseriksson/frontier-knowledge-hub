# Polarization and Spectral Response of Dark Photon Haloscopes: Constructive Lean 4 Universal Haloscope Coupling Power proving incident dark-photon local energy density `pTot` divided into cavity-coupled longitudinal/transverse projection `pCou` and decoupled orthogonal modes `1 <= pOrt` (`pCou + pOrt = pTot`) satisfies `pCou < pTot` and `pTot - pCou = pOrt`.

- **Original Paper:** Miriam Bulliri, Luca Visinelli, [arXiv:2611.41863](https://arxiv.org/abs/2611.41863)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5efd7a0f559aa57e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dphoton_halo.py`](src/verify_dphoton_halo.py), [`lean/DphotonHalo.lean`](lean/DphotonHalo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Miriam Bulliri, Luca Visinelli ([arXiv:2611.41863](https://arxiv.org/abs/2611.41863), *Polarization and Spectral Response of Dark Photon Haloscopes*) study Polarization and Spectral Response of Dark Photon Haloscopes.

## Our Verified Contribution

1. **Universal Haloscope Coupling Power proving incident dark-photon local energy density `pTot` divided into cavity-coupled longitudinal/transverse projection `pCou` and decoupled orthogonal modes `1 <= pOrt` (`pCou + pOrt = pTot`) satisfies `pCou < pTot` and `pTot - pCou = pOrt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Dark-Photon Haloscope Cavity Polarization-Aligned vs Orthogonal Power Split) (Python `0/0/0`, `5efd7a0f559aa57e`):** exact-Q/integer verification.
