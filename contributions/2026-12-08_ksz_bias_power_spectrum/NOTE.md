# CMB Secondary Measurements Rule Out Modified Cosmology for High-Redshift JWST Observations (`arXiv:2612.11182`)

- **Cycle:** `#2252` | **Contrib:** `#19188` | **Sweep:** `#21149`
- **Opportunity ID:** `OPP-2026-12-08-21179`
- **Domain:** `High-Redshift JWST Cosmology & Kinetic SZ Effect (astro-ph.CO)`
- **Python Verifier (`-W error`):** [`verify_ksz_bias_power_spectrum.py`](./verify_ksz_bias_power_spectrum.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6cead189ad58e5cff2ab4460c9b8c422971d040494cdd3e0917f645d8e957f85`
- **Lean 4.36.0 Module:** [`lean/KszBiasPowerSpectrum.lean`](./lean/KszBiasPowerSpectrum.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies scale-dependent galaxy-electron bias b_delta^2(k,z) monotonicity, k-parity, and transverse kSZ kernel P_qperp = (b_delta^2)^2 b_e^2 P_bar.

- Verified 3 exact-Q high-redshift JWST/kSZ bias regimes confirming quadratic bias growth and non-negative transverse momentum spectra
- Formalized 20 Init-only Lean 4.36.0 theorems including kszPerpPow_factored, biasSq_ge_b0, and biasSq_scale_z (ALL_ZERO_BAD)
