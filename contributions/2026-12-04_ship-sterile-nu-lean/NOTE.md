# Sensitivity of the SHiP experiment at CERN to sterile-neutrino-induced oscillations: Constructive Lean 4 Universal Oscillation Unitarity Budget proving active-to-sterile appearance probability `pOsc` and surviving active flux `1 <= pSurv` summing to normalized flux `pOsc + pSurv = pTot` satisfies `pOsc < pTot` and `pTot - pOsc = pSurv`.

- **Original Paper:** SHiP Collaboration, [arXiv:2611.18824](https://arxiv.org/abs/2611.18824)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0bb2d93264700c2d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ship_sterile_nu.py`](src/verify_ship_sterile_nu.py), [`lean/ShipSterileNu.lean`](lean/ShipSterileNu.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

SHiP Collaboration ([arXiv:2611.18824](https://arxiv.org/abs/2611.18824), *Sensitivity of the SHiP experiment at CERN to sterile-neutrino-induced oscillations*) study Sensitivity of the SHiP experiment at CERN to sterile-neutrino-induced oscillations.

## Our Verified Contribution

1. **Universal Oscillation Unitarity Budget proving active-to-sterile appearance probability `pOsc` and surviving active flux `1 <= pSurv` summing to normalized flux `pOsc + pSurv = pTot` satisfies `pOsc < pTot` and `pTot - pOsc = pSurv`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CERN SHiP Sterile-Neutrino Oscillation Transition-Plus-Survival Unitarity Conservation) (Python `0/0/0`, `0bb2d93264700c2d`):** exact-Q/integer verification.
