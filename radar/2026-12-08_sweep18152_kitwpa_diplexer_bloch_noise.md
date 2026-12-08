# Sweep #18152 — Symplectic ABCD Supercell Bloch Dispersion, Ratio-Canceled Noise & TLS Saturation in 3WM KI-TWPA (`arXiv:2612.07832`, Cycle #1480)

- **Date:** 2026-12-08
- **Paper:** *Three-Wave-Mixing Kinetic-Inductance Traveling-Wave Parametric Amplifier with Integrated Diplexers and Bias Tees*, `arXiv:2612.07832` (`quant-ph`)
- **Contribution:** [#16980 — `contributions/2026-12-08_kitwpa_diplexer_bloch_noise/NOTE.md`](../contributions/2026-12-08_kitwpa_diplexer_bloch_noise/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18182` | **Lemma ID:** `LEM-2026-12-08-333316839`
- **Verification:** **CLEAN PASS** — exact Q[i] ABCD unimodularity, Bloch Bragg cutoffs, noise calibration & TLS Pc_on verifier (SHA-256 `0b346bf7eabbb36d2c1a8c1333d1a9424fc2b134806b72d07928bbfb1523b736`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Unit-cell/supercell ABCD matrices over Q[i] preserve det = 1, cyclic trace Tr(T_u^a T_l^b T_u^a) = Tr(T_u^{2a} T_l^b), and exact Bragg passband w^2 <= 4/((L+2L_f)C) < 2/(L_f C).
- Ratio-canceled VNA added-noise formula eliminates arbitrary receiver gain scaling and gives N_add ~ 1.3 photons at 14.8 dB linear gain.
- Quartic kinetic inductance 1+(I/I_2*)^2+(I/I_4*)^4 and pump-shifted TLS critical power P_c^on(P) bound small-signal expansion below pump depletion.
