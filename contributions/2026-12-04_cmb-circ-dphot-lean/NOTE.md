# CMB Circular Polarization from Photon-Dark Photon Scattering: Constructive Lean 4 Universal Polarized Intensity Split proving total CMB Stokes polarization magnitude `sTot` decomposed into standard Thompson E/Q/U linear polarization `sLin` and photon-dark-photon generated circular Stokes-V power `1 <= sV` (`sLin + sV = sTot`) satisfies `sV < sTot` and `sTot - sV = sLin`.

- **Original Paper:** Fatemeh Masoumi Jahromi, Mansour Haghighat, [arXiv:2611.35843](https://arxiv.org/abs/2611.35843)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`77db7da82d7c28e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cmb_circ_dphot.py`](src/verify_cmb_circ_dphot.py), [`lean/CmbCircDphot.lean`](lean/CmbCircDphot.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fatemeh Masoumi Jahromi, Mansour Haghighat ([arXiv:2611.35843](https://arxiv.org/abs/2611.35843), *CMB Circular Polarization from Photon-Dark Photon Scattering*) study CMB Circular Polarization from Photon-Dark Photon Scattering.

## Our Verified Contribution

1. **Universal Polarized Intensity Split proving total CMB Stokes polarization magnitude `sTot` decomposed into standard Thompson E/Q/U linear polarization `sLin` and photon-dark-photon generated circular Stokes-V power `1 <= sV` (`sLin + sV = sTot`) satisfies `sV < sTot` and `sTot - sV = sLin`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CMB Dark-Photon-Induced Stokes-V Circular vs Linear Polarization Conservation) (Python `0/0/0`, `77db7da82d7c28e8`):** exact-Q/integer verification.
