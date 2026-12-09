# A model study of type-XY spin-orbit torque switching under out-of-plane magnetic anisotropy (`arXiv:2612.10522`)

- **Cycle:** `#2549` | **Contrib:** `#21439` | **Sweep:** `#23670`
- **Opportunity ID:** `OPP-2026-12-09-23575`
- **Domain:** `Spintronics, Spin-Orbit Torque Switching & Magnetic Anisotropy (cond-mat.mes-hall)`
- **Python Verifier (`-W error`):** [`verify_spin_orbit_anisotropy_energy.py`](./verify_spin_orbit_anisotropy_energy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=deeaef301781a54a199186548473e8449e9bf2c7a58b1c1380028ac6cbd2e556`
- **Lean 4.36.0 Module:** [`lean/SpinOrbitAnisotropyEnergy.lean`](./lean/SpinOrbitAnisotropyEnergy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rational unit magnetization sphere m_x^2+m_y^2+m_z^2=1, in-plane XY barrier w_x-w_y=(1/2)B_0(N_x-N_y), and Gilbert damping positivity.

- Verified 3 exact-Q Pythagorean magnetization sphere, XY anisotropy energy barrier, and Gilbert damping scale checks
- Formalized 20 Init-only Lean 4.36.0 theorems including in_plane_mz_complement, xy_barrier_nonneg, and damping_denom_ge_one (ALL_ZERO_BAD)
