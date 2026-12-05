# Quantum Hardware Measurement Experiments for the Lattice Boltzmann Method: Constructive Lean 4 Universal DdQq Population-Count Lower Bound proving a Lattice-Boltzmann stencil with `1 <= qVel` discrete velocities on `1 <= nSites` lattice nodes requires at least `nSites <= qVel * nSites` and `qVel <= qVel * nSites` distribution amplitudes.

- **Original Paper:** Melvina Quartey, Oskari Kerppo, Ossi Niemimäki, William Steadman, Lucy T. Zhang, Valtteri Lahtinen, [arXiv:2612.05814](https://arxiv.org/abs/2612.05814)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`73372cdeab11a9db`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qhw_lbm_meas.py`](src/verify_qhw_lbm_meas.py), [`lean/QhwLbmMeas.lean`](lean/QhwLbmMeas.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Melvina Quartey, Oskari Kerppo, Ossi Niemimäki, William Steadman, Lucy T. Zhang, Valtteri Lahtinen ([arXiv:2612.05814](https://arxiv.org/abs/2612.05814), *Quantum Hardware Measurement Experiments for the Lattice Boltzmann Method*) study Quantum Hardware Measurement Experiments for the Lattice Boltzmann Method.

## Our Verified Contribution

1. **Universal DdQq Population-Count Lower Bound proving a Lattice-Boltzmann stencil with `1 <= qVel` discrete velocities on `1 <= nSites` lattice nodes requires at least `nSites <= qVel * nSites` and `qVel <= qVel * nSites` distribution amplitudes. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Lattice-Boltzmann Discrete-Velocity State-Space Dimension) (Python `0/0/0`, `73372cdeab11a9db`):** exact-Q/integer verification.
