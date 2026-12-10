# Sweep #29875 — Nonlinear sources of single photons at near-visible wavelengths using small cross-section silicon nitride waveguides (`arXiv:2612.15429`, Cycle #3414)

- **Date:** 2026-12-10
- **Paper:** *Nonlinear sources of single photons at near-visible wavelengths using small cross-section silicon nitride waveguides*, `arXiv:2612.15429` (`Quantum Physics (quant-ph); Optics (physics.optics)`)
- **Contribution:** [#26784 — `contributions/2026-12-10_sin_waveguide_single_photons/NOTE.md`](../contributions/2026-12-10_sin_waveguide_single_photons/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29780` | **Verifier SHA-256:** `a8d437ee35daca4f54fd63777d506220a6fb55ee3e68113f1c63bcbf0b9ac2d1`
- **Verification:** **CLEAN PASS** — `python -W error verify_sin_waveguide_single_photons.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SinWaveguideSinglePhotons.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q integrated-photonics suites confirming CAR = 2.4, 1 MHz PGR at 8.6 mW, quadratic SFWM crossover, and sub-Poissonian g_h^(2)(0) = 0.7 < 1
- Formalized 20 Init-only Lean 4.36.0 theorems including sfwm_quadratic_beats_linear, heralded_g2_antibunching, and four_wave_mixing_energy_conserved (ALL_ZERO_BAD)
