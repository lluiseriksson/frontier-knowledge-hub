# Nonlinear sources of single photons at near-visible wavelengths using small cross-section silicon nitride waveguides (`arXiv:2612.15429`)

- **Cycle:** `#3414` | **Contrib:** `#26784` | **Sweep:** `#29875`
- **Opportunity ID:** `OPP-2026-12-10-29780`
- **Domain:** `Quantum Physics (quant-ph); Optics (physics.optics)`
- **Python Verifier (`-W error`):** [`verify_sin_waveguide_single_photons.py`](./verify_sin_waveguide_single_photons.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a8d437ee35daca4f54fd63777d506220a6fb55ee3e68113f1c63bcbf0b9ac2d1`
- **Lean 4.36.0 Module:** [`SinWaveguideSinglePhotons.lean`](./SinWaveguideSinglePhotons.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 140 nm SiN microresonator (Q_L = 3.65e4) CAR = 2.4 & 1 MHz PGR coincidence algebra (eq:PGR, eq:CAR), quadratic SFWM vs linear pump/Raman crossover at 5.0 mW (eq:singles), and heralded anti-bunching autocorrelation g_h^(2)(0) = 7/10 < 1.

- Verified 3 exact-Q integrated-photonics suites confirming CAR = 2.4, 1 MHz PGR at 8.6 mW, quadratic SFWM crossover, and sub-Poissonian g_h^(2)(0) = 0.7 < 1
- Formalized 20 Init-only Lean 4.36.0 theorems including sfwm_quadratic_beats_linear, heralded_g2_antibunching, and four_wave_mixing_energy_conserved (ALL_ZERO_BAD)
