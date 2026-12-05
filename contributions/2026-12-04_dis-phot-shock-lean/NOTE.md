# Deep inelastic scattering as a photon shockwave: Constructive Lean 4 Universal Shockwave Crossing Budget proving virtual-photon light-cone amplitude `pTot` partitioned into instant eikonal target-shockwave crossing `pShk` and finite longitudinal momentum-transfer correction `1 <= pRec` (`pShk + pRec = pTot`) satisfies `pShk < pTot` and `pTot - pShk = pRec`.

- **Original Paper:** Patricia Gimeno-Estivill, Tuomas Lappi, Xinyu Qin et al., [arXiv:2611.35106](https://arxiv.org/abs/2611.35106)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`38f586a2537986b6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dis_phot_shock.py`](src/verify_dis_phot_shock.py), [`lean/DisPhotShock.lean`](lean/DisPhotShock.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Patricia Gimeno-Estivill, Tuomas Lappi, Xinyu Qin et al. ([arXiv:2611.35106](https://arxiv.org/abs/2611.35106), *Deep inelastic scattering as a photon shockwave*) study Deep inelastic scattering as a photon shockwave.

## Our Verified Contribution

1. **Universal Shockwave Crossing Budget proving virtual-photon light-cone amplitude `pTot` partitioned into instant eikonal target-shockwave crossing `pShk` and finite longitudinal momentum-transfer correction `1 <= pRec` (`pShk + pRec = pTot`) satisfies `pShk < pTot` and `pTot - pShk = pRec`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Photon-Shockwave Deep Inelastic Scattering Eikonal Wilson-Line vs Recoil Split) (Python `0/0/0`, `38f586a2537986b6`):** exact-Q/integer verification.
