# Sweep #23670 — A model study of type-XY spin-orbit torque switching under out-of-plane magnetic anisotropy (`arXiv:2612.10522`, Cycle #2549)

- **Date:** 2026-12-09
- **Paper:** *A model study of type-XY spin-orbit torque switching under out-of-plane magnetic anisotropy*, `arXiv:2612.10522` (`Spintronics, Spin-Orbit Torque Switching & Magnetic Anisotropy (cond-mat.mes-hall)`)
- **Contribution:** [#21439 — `contributions/2026-12-09_spin_orbit_anisotropy_energy/NOTE.md`](../contributions/2026-12-09_spin_orbit_anisotropy_energy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23575` | **Verifier SHA-256:** `deeaef301781a54a199186548473e8449e9bf2c7a58b1c1380028ac6cbd2e556`
- **Verification:** **CLEAN PASS** — `python -W error verify_spin_orbit_anisotropy_energy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpinOrbitAnisotropyEnergy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Pythagorean magnetization sphere, XY anisotropy energy barrier, and Gilbert damping scale checks
- Formalized 20 Init-only Lean 4.36.0 theorems including in_plane_mz_complement, xy_barrier_nonneg, and damping_denom_ge_one (ALL_ZERO_BAD)
