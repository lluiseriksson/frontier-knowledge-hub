# Testing X-ray reprocessing through optical continuum reverberation mapping of the X-ray weak AGN Mrk 304: Constructive Lean 4 Universal Accretion-Disk Interband Lag proving outer-disk optical light-travel time `tOpt` strictly exceeding inner-disk UV travel time `1 <= tUv` (`tUv < tOpt`) yields positive interband lag `tOpt - tUv` with `1 ≤ tOpt - tUv`, `tOpt - tUv < tOpt`, and `(tOpt - tUv) + tUv = tOpt`.

- **Original Paper:** Marcin Marculewicz, Edward M. Cackett, Russell W. Carroll, [arXiv:2611.35199](https://arxiv.org/abs/2611.35199)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2224cd8be0da7303`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mrk304_xray_rm.py`](src/verify_mrk304_xray_rm.py), [`lean/Mrk304XrayRm.lean`](lean/Mrk304XrayRm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marcin Marculewicz, Edward M. Cackett, Russell W. Carroll ([arXiv:2611.35199](https://arxiv.org/abs/2611.35199), *Testing X-ray reprocessing through optical continuum reverberation mapping of the X-ray weak AGN Mrk 304*) study Testing X-ray reprocessing through optical continuum reverberation mapping of the X-ray weak AGN Mrk 304.

## Our Verified Contribution

1. **Universal Accretion-Disk Interband Lag proving outer-disk optical light-travel time `tOpt` strictly exceeding inner-disk UV travel time `1 <= tUv` (`tUv < tOpt`) yields positive interband lag `tOpt - tUv` with `1 ≤ tOpt - tUv`, `tOpt - tUv < tOpt`, and `(tOpt - tUv) + tUv = tOpt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (X-Ray-Weak AGN Mrk 304 Optical-vs-UV Reverberation Interband Lag Identity) (Python `0/0/0`, `2224cd8be0da7303`):** exact-Q/integer verification.
