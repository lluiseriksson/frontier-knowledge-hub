# Replication Design, Identification and Minimax Estimation of Nonlinear Latent Covariance (`arXiv:2612.09269`)

- **Cycle:** `#3026` | **Contrib:** `#24541` | **Sweep:** `#27262`
- **Opportunity ID:** `OPP-2026-12-10-27167`
- **Domain:** `Statistics Theory & Methodology (math.ST; stat.ME)`
- **Python Verifier (`-W error`):** [`verify_nonlinear_latent_cov.py`](./verify_nonlinear_latent_cov.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=aeb6b2e423617efa20c29a68f7fab06d8efeca233ac516eaa1faec0f767d4d02`
- **Lean 4.36.0 Module:** [`NonlinearLatentCov.lean`](./NonlinearLatentCov.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies subset-sum moment identification criterion A(m) != empty eq:allocation, PSD and spectral gap of empirical nonlinear covariance C_d = D_d - mu_d (x) mu_d eq:targets / eq:gap, and cone variance-bias exponent balance eq:cone-var / eq:cone-bias.

- Verified 3 exact-Q/combinatorial suites covering replication subset-sum parity obstructions, 2x2 nonlinear covariance spectra, and minimax cone rates
- Formalized 20 Init-only Lean 4.36.0 theorems including empirical_var_two_point, minimax_exponent_balance, and bernoulli_variance_max_quarter (ALL_ZERO_BAD)
