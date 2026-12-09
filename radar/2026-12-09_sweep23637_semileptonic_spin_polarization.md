# Sweep #23637 — T-asymmetry due to specific polarizations of muon and vector mesons in the semileptonic decays of B+ and D+ -> V mu+ nu (`arXiv:2612.10597`, Cycle #2516)

- **Date:** 2026-12-09
- **Paper:** *T-asymmetry due to specific polarizations of muon and vector mesons in the semileptonic decays of B+ and D+ -> V mu+ nu*, `arXiv:2612.10597` (`Semileptonic Meson Decays, Lorentz Spin 4-Vectors & T-Asymmetry (hep-ph)`)
- **Contribution:** [#21406 — `contributions/2026-12-09_semileptonic_spin_polarization/NOTE.md`](../contributions/2026-12-09_semileptonic_spin_polarization/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23542` | **Verifier SHA-256:** `8b5c24b662644b25a5ea79ac9f992a7267874f5929c80b1c0d75b41d6c508839`
- **Verification:** **CLEAN PASS** — `python -W error verify_semileptonic_spin_polarization.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SemileptonicSpinPolarization.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Minkowski spin orthogonality, vector-meson polarization normalization, and T-odd sign-inversion checks
- Formalized 20 Init-only Lean 4.36.0 theorems including spin_lorentz_orthog_scaled, longit_pol_dot_momentum, and t_asym_odd_flip (ALL_ZERO_BAD)
