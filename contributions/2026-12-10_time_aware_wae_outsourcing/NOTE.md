# Time-Aware Wasserstein Autoencoders via the Noise Outsourcing Lemma (`arXiv:2612.09563`)

- **Cycle:** `#2901` | **Contrib:** `#23666` | **Sweep:** `#26247`
- **Opportunity ID:** `OPP-2026-12-10-26152`
- **Domain:** `Machine Learning & Optimal Transport (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_time_aware_wae.py`](./verify_time_aware_wae.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4fcbb37deb5d155d4ffba8ac78d004b84bf9858bbe06706b1fe6b49a7ac44e28`
- **Lean 4.36.0 Module:** [`TimeAwareWAE.lean`](./TimeAwareWAE.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies unified two-channel prediction coordinates eq:app-pr, RKHS polynomial MMD^2 non-negativity eq:mmd, Gaussian beta-flow contraction prop:gauss-beta, and fixed-point geometric series cor:fixed-point.

- Verified 3 exact-Q suites covering two-channel noise outsourcing cancellation, quadratic RKHS empirical MMD^2, and exact Gaussian contraction ratios
- Formalized 20 Init-only Lean 4.36.0 theorems including two_channel_reparam_identity, gaussian_beta_denom_pos, and wae_penalty_additive_monotone (ALL_ZERO_BAD)
