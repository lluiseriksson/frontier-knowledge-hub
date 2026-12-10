# Arrow of Time beyond Additive Pair Statistics (`arXiv:2612.08868`)

- **Cycle:** `#3176` | **Contrib:** `#25431` | **Sweep:** `#28302`
- **Opportunity ID:** `OPP-2026-12-10-28207`
- **Domain:** `Statistical Mechanics (cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_arrow_time_bispectrum.py`](./verify_arrow_time_bispectrum.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0f27158cd0b07282eccdf5cffc119f0f2a3efc4c92c50d090f554ece7683eca5`
- **Lean 4.36.0 Module:** [`ArrowTimeBispectrum.lean`](./ArrowTimeBispectrum.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact OU tridiagonal precision inversion Sigma*M = I_3 eq:em-ou, exact bispectrum variance V_B = 8192/27 and arrow gap mu_B^2/V_B = 3326427/214748364800 eq:em-exact/eq:gap, and time-reversal antisymmetry.

- Verified 3 exact-Q non-equilibrium OU suites confirming precision inverse M, exact paper constants V_B = 8192/27 and I_3^- - I_A^- = 3326427/214748364800, and B_3 o R = -B_3
- Formalized 20 Init-only Lean 4.36.0 theorems including b3_antisym_time_reversal, variance_b_pos_when_diag_pos, and info_projection_orthogonality (ALL_ZERO_BAD)
