# Horizontal velocity eigenfunctions of solar inertial modes using local correlation tracking of magnetic features: Constructive Lean 4 Universal Inertial-Mode Kinetic Energy Split proving total LCT horizontal-mode power `pTot` partitioned into equatorial Rossby modes `pRoss` and high-latitude inertial modes `1 <= pHigh` (`pRoss + pHigh = pTot`) satisfies `pRoss < pTot` and `pTot - pRoss = pHigh`.

- **Original Paper:** Neelanchal Joshi, Z. -C. Liang, D. Fournier et al., [arXiv:2611.34365](https://arxiv.org/abs/2611.34365)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`74f70dfb50ae431c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_solar_inert_lct.py`](src/verify_solar_inert_lct.py), [`lean/SolarInertLct.lean`](lean/SolarInertLct.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Neelanchal Joshi, Z. -C. Liang, D. Fournier et al. ([arXiv:2611.34365](https://arxiv.org/abs/2611.34365), *Horizontal velocity eigenfunctions of solar inertial modes using local correlation tracking of magnetic features*) study Horizontal velocity eigenfunctions of solar inertial modes using local correlation tracking of magnetic features.

## Our Verified Contribution

1. **Universal Inertial-Mode Kinetic Energy Split proving total LCT horizontal-mode power `pTot` partitioned into equatorial Rossby modes `pRoss` and high-latitude inertial modes `1 <= pHigh` (`pRoss + pHigh = pTot`) satisfies `pRoss < pTot` and `pTot - pRoss = pHigh`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Solar Inertial-Mode LCT Horizontal-Velocity Energy Decomposition) (Python `0/0/0`, `74f70dfb50ae431c`):** exact-Q/integer verification.
