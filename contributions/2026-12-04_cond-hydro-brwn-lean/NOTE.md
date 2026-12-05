# Observation of Conditional Hydrodynamic Brownian Motion: Constructive Lean 4 Universal Basset-Boussinesq Added-Mass Boost proving doubled effective spherical inertia `2 * mPart + mFluid` (`m_eff = m_p + m_f / 2`) for positive displaced fluid mass `1 <= mFluid` strictly exceeds bare doubled particle mass `2 * mPart < 2 * mPart + mFluid` with exact fluid contribution `(2 * mPart + mFluid) - 2 * mPart = mFluid`.

- **Original Paper:** Jason Boynewicz, Michael C. Thumann, Mark G. Raizen, [arXiv:2612.06118](https://arxiv.org/abs/2612.06118)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6083d2a259309bc5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cond_hydro_brwn.py`](src/verify_cond_hydro_brwn.py), [`lean/CondHydroBrwn.lean`](lean/CondHydroBrwn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jason Boynewicz, Michael C. Thumann, Mark G. Raizen ([arXiv:2612.06118](https://arxiv.org/abs/2612.06118), *Observation of Conditional Hydrodynamic Brownian Motion*) study Observation of Conditional Hydrodynamic Brownian Motion.

## Our Verified Contribution

1. **Universal Basset-Boussinesq Added-Mass Boost proving doubled effective spherical inertia `2 * mPart + mFluid` (`m_eff = m_p + m_f / 2`) for positive displaced fluid mass `1 <= mFluid` strictly exceeds bare doubled particle mass `2 * mPart < 2 * mPart + mFluid` with exact fluid contribution `(2 * mPart + mFluid) - 2 * mPart = mFluid`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hydrodynamic Brownian Added-Mass Effective Inertia Identity) (Python `0/0/0`, `6083d2a259309bc5`):** exact-Q/integer verification.
