# PhotonJEPA: Self-Supervised Learning in Low Light with Single-Photon Cameras: Constructive Lean 4 Universal SPAD Photon-Count Conservation proving recorded single-photon arrivals `nTot = nSig + nDark` satisfy `nSig <= nTot ∧ nTot - nSig = nDark`

- **Original Paper:** Tzofi Klinghoffer, Siddharth Somasundaram, Paul Pu Liang, Ramesh Raskar, [arXiv:2612.04983](https://arxiv.org/abs/2612.04983)
- **Date (UTC):** 2026-12-04T18:59:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`abe5779314a42aee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_photonjepa_spad.py`](src/verify_photonjepa_spad.py), [`lean/PhotonjepaSpad.lean`](lean/PhotonjepaSpad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tzofi Klinghoffer, Siddharth Somasundaram, Paul Pu Liang, Ramesh Raskar ([arXiv:2612.04983](https://arxiv.org/abs/2612.04983), *PhotonJEPA: Self-Supervised Learning in Low Light with Single-Photon Cameras*) study PhotonJEPA: Self-Supervised Learning in Low Light with Single-Photon Cameras.

## Our Verified Contribution

1. **Universal SPAD Photon-Count Conservation proving recorded single-photon arrivals `nTot = nSig + nDark` satisfy `nSig <= nTot ∧ nTot - nSig = nDark` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PhotonJEPA Single-Photon Camera Signal-vs-Dark-Count Conservation) (Python `0/0/0`, `abe5779314a42aee`):** exact-Q/integer verification.
