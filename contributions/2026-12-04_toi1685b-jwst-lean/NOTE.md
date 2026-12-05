# A Featureless JWST NIRISS/SOSS Spectrum Reveals No Primary Atmosphere on the Hot Super-Earth TOI-1685b and Suggests Sequestration of Light Elements in the Interior: Constructive Lean 4 Universal Volatile-Sequestration Split proving total light-element budget `vTot` split between interior-sequestered volatiles `vInt` and upper-bound residual envelope `1 <= vAtm` (`vInt + vAtm = vTot`) satisfies `vInt < vTot` and `vTot - vInt = vAtm`.

- **Original Paper:** Hanna Adamski, Hilke E. Schlichting, Bjorn Benneke et al., [arXiv:2611.35331](https://arxiv.org/abs/2611.35331)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c8d6ef34b885964f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_toi1685b_jwst.py`](src/verify_toi1685b_jwst.py), [`lean/Toi1685bJwst.lean`](lean/Toi1685bJwst.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hanna Adamski, Hilke E. Schlichting, Bjorn Benneke et al. ([arXiv:2611.35331](https://arxiv.org/abs/2611.35331), *A Featureless JWST NIRISS/SOSS Spectrum Reveals No Primary Atmosphere on the Hot Super-Earth TOI-1685b and Suggests Sequestration of Light Elements in the Interior*) study A Featureless JWST NIRISS/SOSS Spectrum Reveals No Primary Atmosphere on the Hot Super-Earth TOI-1685b and Suggests Sequestration of Light Elements in the Interior.

## Our Verified Contribution

1. **Universal Volatile-Sequestration Split proving total light-element budget `vTot` split between interior-sequestered volatiles `vInt` and upper-bound residual envelope `1 <= vAtm` (`vInt + vAtm = vTot`) satisfies `vInt < vTot` and `vTot - vInt = vAtm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hot Super-Earth TOI-1685b Interior-Sequestration vs Residual-Envelope Budget) (Python `0/0/0`, `c8d6ef34b885964f`):** exact-Q/integer verification.
