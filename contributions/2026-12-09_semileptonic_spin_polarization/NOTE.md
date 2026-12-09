# T-asymmetry due to specific polarizations of muon and vector mesons in the semileptonic decays of B+ and D+ -> V mu+ nu (`arXiv:2612.10597`)

- **Cycle:** `#2516` | **Contrib:** `#21406` | **Sweep:** `#23637`
- **Opportunity ID:** `OPP-2026-12-09-23542`
- **Domain:** `Semileptonic Meson Decays, Lorentz Spin 4-Vectors & T-Asymmetry (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_semileptonic_spin_polarization.py`](./verify_semileptonic_spin_polarization.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8b5c24b662644b25a5ea79ac9f992a7267874f5929c80b1c0d75b41d6c508839`
- **Lean 4.36.0 Module:** [`lean/SemileptonicSpinPolarization.lean`](./lean/SemileptonicSpinPolarization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies muon spin orthogonality p_mu . S_mu = 0, longitudinal/transverse polarization normalization eps^2 = -1, and T-odd asymmetry flip.

- Verified 3 exact-Q Minkowski spin orthogonality, vector-meson polarization normalization, and T-odd sign-inversion checks
- Formalized 20 Init-only Lean 4.36.0 theorems including spin_lorentz_orthog_scaled, longit_pol_dot_momentum, and t_asym_odd_flip (ALL_ZERO_BAD)
