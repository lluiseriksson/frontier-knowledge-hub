# Cycle #2069 — Pulsar Wind Nebula Magnetic Spindown & Three-Phase Expansion Exponents (`arXiv:2612.11600`)

- **Paper:** L. M. de Sá, G. Cozzolongo, T. Wach, A. M. W. Mitchell, *Generating a synthetic population of gamma-ray pulsar wind nebulae and halos*, [`arXiv:2612.11600`](https://arxiv.org/abs/2612.11600) (`astro-ph.HE`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_pulsar_wind_nebula_spindown_power.py`](./verify_pulsar_wind_nebula_spindown_power.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/PulsarWindNebulaSpindownPower.lean`](./lean/PulsarWindNebulaSpindownPower.lean)

## Verified Core Results
1. **Dipole Spindown Braking Rate (`eq:omega_ev_def`) & Field Decay Floor (`eq:bfield_ev_def`):** Exact rational checks that `-Omega_dot = K B^2 Omega^3 >= 0`, `B(t) = B_min + (B_0 - B_min) w(t) in [B_min, B_0]` for decay weights `w in [0, 1]`.
2. **PWN Three-Regime Expansion Exponent Ordering (`eq:pwn_radius_t_case1`):** Exact ordering `6/5 > 1 > 3/10 > 0` across free expansion (`t <= tau_0`), reverberation transition (`tau_0 < t <= t_rs`), and Sedov-Taylor deceleration (`t > t_rs`).
