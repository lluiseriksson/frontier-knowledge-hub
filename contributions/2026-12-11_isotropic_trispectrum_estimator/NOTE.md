# Optimal Estimator for the Trispectrum Amplitude Given a Model in the Isotropic Basis (`arXiv:2612.17301`)

- **Cycle:** `#3484` | **Contrib:** `#27239` | **Sweep:** `#30390`
- **Opportunity ID:** `OPP-2026-12-11-30295`
- **Domain:** `Cosmology and Nongalactic Astrophysics (astro-ph.CO)`
- **Python Verifier (`-W error`):** [`verify_isotropic_trispectrum_estimator.py`](./verify_isotropic_trispectrum_estimator.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f99b835f81ec28a1448e94bde8e3902fd7e51b7255e98eee4a4e3a55aecd7170`
- **Lean 4.36.0 Module:** [`IsotropicTrispectrumEstimator.lean`](./IsotropicTrispectrumEstimator.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies filtered-cubic momentum substitution k_1 + k_2 + k_3 + k_4 = 0 (eq:filtered_cubic_expanded), exact Z_5 cyclic triple-convolution associativity & sum identity eq:delta_cubed == eq:delta_cubed_conv, and isotropic basis Wigner-3j triangle constraints & parity phases (-1)^{l_1+l_2+l_3}.

- Verified 3 exact-Q cosmological-trispectrum suites confirming 3D momentum-conservation change of variables, Z_5 triple-convolution identity, and 3j triangle/parity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including momentum_conservation_change_of_vars, filtered_cubic_momentum_recovery, and wigner3j_triangle_sums_nonneg (ALL_ZERO_BAD)
