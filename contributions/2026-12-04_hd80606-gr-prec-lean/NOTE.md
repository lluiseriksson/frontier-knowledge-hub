# The high-eccentricity exoplanet HD 80606 b: Probing general relativistic apsidal precession and tidal effects: Constructive Lean 4 Universal Periastron Precession Split proving observed apsidal drift `wTot` decomposed into post-Newtonian 1PN GR precession `1 <= wGr` and quadrupole-tide rate `1 <= wTid` (`wGr + wTid = wTot`) satisfies `2 <= wTot`, `wGr < wTot`, and `wTot - wGr = wTid`.

- **Original Paper:** Siska-Lut Buelens, Erica Thygesen, Neda Heidari et al., [arXiv:2611.40212](https://arxiv.org/abs/2611.40212)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`61b3d39775e20cea`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hd80606_gr_prec.py`](src/verify_hd80606_gr_prec.py), [`lean/Hd80606GrPrec.lean`](lean/Hd80606GrPrec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Siska-Lut Buelens, Erica Thygesen, Neda Heidari et al. ([arXiv:2611.40212](https://arxiv.org/abs/2611.40212), *The high-eccentricity exoplanet HD 80606 b: Probing general relativistic apsidal precession and tidal effects*) study The high-eccentricity exoplanet HD 80606 b: Probing general relativistic apsidal precession and tidal effects.

## Our Verified Contribution

1. **Universal Periastron Precession Split proving observed apsidal drift `wTot` decomposed into post-Newtonian 1PN GR precession `1 <= wGr` and quadrupole-tide rate `1 <= wTid` (`wGr + wTid = wTot`) satisfies `2 <= wTot`, `wGr < wTot`, and `wTot - wGr = wTid`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (High-Eccentricity Exoplanet HD 80606 b GR Precession vs Tidal Rate Decomposition) (Python `0/0/0`, `61b3d39775e20cea`):** exact-Q/integer verification.
