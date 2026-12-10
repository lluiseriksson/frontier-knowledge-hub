# Sweep #28326 — Balmer Degeneracies and Paschen Diagnostics in Little Red Dots (`arXiv:2612.08796`, Cycle #3200)

- **Date:** 2026-12-10
- **Paper:** *Balmer Degeneracies and Paschen Diagnostics in Little Red Dots*, `arXiv:2612.08796` (`Astrophysics of Galaxies (astro-ph.GA)`)
- **Contribution:** [#25455 — `contributions/2026-12-10_lrd_balmer_paschen/NOTE.md`](../contributions/2026-12-10_lrd_balmer_paschen/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28231` | **Verifier SHA-256:** `d361814dafa0973e6c7df3220f1fd889f928e0ccf50e0e197f48689313526f3e`
- **Verification:** **CLEAN PASS** — `python -W error verify_lrd_balmer_paschen.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LrdBalmerPaschen.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q radiative-transfer suites confirming Poisson R_2 == 1, exact two-cloud Cauchy-Schwarz excess gap 2 giving R_2 = 11/9 > 1, and monotonic Girsanov escape weights
- Formalized 20 Init-only Lean 4.36.0 theorems including lagrange_two_cloud_cs_identity, cauchy_schwarz_gap_nonneg, and escape_fraction_upper_one (ALL_ZERO_BAD)
