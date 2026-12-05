# Boundary Compatibility, Coupling-Compactness Locking, and Tidal Nonuniqueness in Metric-First Anisotropic Stars of Linear $f(R,T)$ Gravity: Constructive Lean 4 Universal Anisotropic Junction Stress Split proving total interior stellar pressure budget `pTot` partitioned into radial pressure `1 <= pRad` and transverse anisotropy term `1 <= pTan` (`pRad + pTan = pTot`) satisfies `2 <= pTot`, `pRad < pTot`, and `pTot - pRad = pTan`.

- **Original Paper:** D. M. Pandya, Hemani R. Acharya, Bharatkumar B. Parekh et al., [arXiv:2611.35076](https://arxiv.org/abs/2611.35076)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2c003c4167b11f42`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_frt_aniso_comp.py`](src/verify_frt_aniso_comp.py), [`lean/FrtAnisoComp.lean`](lean/FrtAnisoComp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

D. M. Pandya, Hemani R. Acharya, Bharatkumar B. Parekh et al. ([arXiv:2611.35076](https://arxiv.org/abs/2611.35076), *Boundary Compatibility, Coupling-Compactness Locking, and Tidal Nonuniqueness in Metric-First Anisotropic Stars of Linear $f(R,T)$ Gravity*) study Boundary Compatibility, Coupling-Compactness Locking, and Tidal Nonuniqueness in Metric-First Anisotropic Stars of Linear $f(R,T)$ Gravity.

## Our Verified Contribution

1. **Universal Anisotropic Junction Stress Split proving total interior stellar pressure budget `pTot` partitioned into radial pressure `1 <= pRad` and transverse anisotropy term `1 <= pTan` (`pRad + pTan = pTot`) satisfies `2 <= pTot`, `pRad < pTot`, and `pTot - pRad = pTan`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Linear f(R,T) Metric-First Anisotropic Star Pressure & Compactness Locking) (Python `0/0/0`, `2c003c4167b11f42`):** exact-Q/integer verification.
