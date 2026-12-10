# Balmer Degeneracies and Paschen Diagnostics in Little Red Dots (`arXiv:2612.08796`)

- **Cycle:** `#3200` | **Contrib:** `#25455` | **Sweep:** `#28326`
- **Opportunity ID:** `OPP-2026-12-10-28231`
- **Domain:** `Astrophysics of Galaxies (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_lrd_balmer_paschen.py`](./verify_lrd_balmer_paschen.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d361814dafa0973e6c7df3220f1fd889f928e0ccf50e0e197f48689313526f3e`
- **Lean 4.36.0 Module:** [`LrdBalmerPaschen.lean`](./LrdBalmerPaschen.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Poisson diagnostic R_2(T) = 2*p_0(0)*p_0(2)/p_0(1)^2 = 1 eq:R2_def, inhomogeneous two-cloud Cauchy-Schwarz separation R_2 > 1, and Girsanov escape-fraction monotonicity eq:girsanov_weights.

- Verified 3 exact-Q radiative-transfer suites confirming Poisson R_2 == 1, exact two-cloud Cauchy-Schwarz excess gap 2 giving R_2 = 11/9 > 1, and monotonic Girsanov escape weights
- Formalized 20 Init-only Lean 4.36.0 theorems including lagrange_two_cloud_cs_identity, cauchy_schwarz_gap_nonneg, and escape_fraction_upper_one (ALL_ZERO_BAD)
