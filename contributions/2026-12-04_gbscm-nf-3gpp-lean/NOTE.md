# Propagation-Mechanism-Dependent Wideband Near-Field Extension of the 3GPP Geometry-Based Stochastic Channel Model: Constructive Lean 4 Universal Rayleigh-Boundary Quadrupling proving doubling antenna aperture `1 <= dAp` to `2 * dAp` quadruples the Fraunhofer near-field boundary `2 * (2 * dAp)^2 = 4 * (2 * dAp^2)` with strict expansion `2 * dAp^2 < 2 * (2 * dAp)^2`.

- **Original Paper:** Shrayan Das, Tommaso Zugno, Mate Boban, Pekka Kyösti, [arXiv:2612.05750](https://arxiv.org/abs/2612.05750)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0bee22c2d2e06676`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gbscm_nf_3gpp.py`](src/verify_gbscm_nf_3gpp.py), [`lean/GbscmNf3gpp.lean`](lean/GbscmNf3gpp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shrayan Das, Tommaso Zugno, Mate Boban, Pekka Kyösti ([arXiv:2612.05750](https://arxiv.org/abs/2612.05750), *Propagation-Mechanism-Dependent Wideband Near-Field Extension of the 3GPP Geometry-Based Stochastic Channel Model*) study Propagation-Mechanism-Dependent Wideband Near-Field Extension of the 3GPP Geometry-Based Stochastic Channel Model.

## Our Verified Contribution

1. **Universal Rayleigh-Boundary Quadrupling proving doubling antenna aperture `1 <= dAp` to `2 * dAp` quadruples the Fraunhofer near-field boundary `2 * (2 * dAp)^2 = 4 * (2 * dAp^2)` with strict expansion `2 * dAp^2 < 2 * (2 * dAp)^2`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (3GPP Near-Field Rayleigh-Distance Quadratic Aperture Scaling Identity) (Python `0/0/0`, `0bee22c2d2e06676`):** exact-Q/integer verification.
