# Sweep #30390 — Optimal Estimator for the Trispectrum Amplitude Given a Model in the Isotropic Basis (`arXiv:2612.17301`, Cycle #3484)

- **Date:** 2026-12-11
- **Paper:** *Optimal Estimator for the Trispectrum Amplitude Given a Model in the Isotropic Basis*, `arXiv:2612.17301` (`Cosmology and Nongalactic Astrophysics (astro-ph.CO)`)
- **Contribution:** [#27239 — `contributions/2026-12-11_isotropic_trispectrum_estimator/NOTE.md`](../contributions/2026-12-11_isotropic_trispectrum_estimator/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30295` | **Verifier SHA-256:** `f99b835f81ec28a1448e94bde8e3902fd7e51b7255e98eee4a4e3a55aecd7170`
- **Verification:** **CLEAN PASS** — `python -W error verify_isotropic_trispectrum_estimator.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IsotropicTrispectrumEstimator.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cosmological-trispectrum suites confirming 3D momentum-conservation change of variables, Z_5 triple-convolution identity, and 3j triangle/parity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including momentum_conservation_change_of_vars, filtered_cubic_momentum_recovery, and wigner3j_triangle_sums_nonneg (ALL_ZERO_BAD)
