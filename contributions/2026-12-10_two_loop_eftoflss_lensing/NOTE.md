# Constraining the two-loop EFTofLSS dark matter counterterms with weak lensing (`arXiv:2612.15432`)

- **Cycle:** `#3411` | **Contrib:** `#26781` | **Sweep:** `#29872`
- **Opportunity ID:** `OPP-2026-12-10-29777`
- **Domain:** `Cosmology and Nongalactic Astrophysics (astro-ph.CO)`
- **Python Verifier (`-W error`):** [`verify_two_loop_eftoflss_lensing.py`](./verify_two_loop_eftoflss_lensing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d71f764cef746f0fc8ba6c4e9084c12e215827368d5153b8fe79e375d441f802`
- **Lean 4.36.0 Module:** [`TwoLoopEftoflssLensing.lean`](./TwoLoopEftoflssLensing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies EFTofLSS UV counterterm damping P_{c_s}(k,z) < 0 & exact k^2 scaling (1loop_cs), Planck CMB + DES Y3 S_8 constraint tightness sig_joint (0.00905) < sig_CMB (0.0155) < sig_DES (0.0355), and Limber lensing kernel midpoint maximum chi*(chi_* - chi)/chi_* <= chi_*/4 (eq:lensing_potential).

- Verified 3 exact-Q EFTofLSS weak-lensing suites confirming counterterm k^2 damping, CMB+DES S_8 tension & joint precision gain, and Limber kernel midpoint bound
- Formalized 20 Init-only Lean 4.36.0 theorems including eft_counterterm_damping_sign, limber_kernel_midpoint_max, and eft_counterterm_k_squared_scaling (ALL_ZERO_BAD)
