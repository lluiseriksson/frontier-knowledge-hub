# Sweep #27262 — Replication Design, Identification and Minimax Estimation of Nonlinear Latent Covariance (`arXiv:2612.09269`, Cycle #3026)

- **Date:** 2026-12-10
- **Paper:** *Replication Design, Identification and Minimax Estimation of Nonlinear Latent Covariance*, `arXiv:2612.09269` (`Statistics Theory & Methodology (math.ST; stat.ME)`)
- **Contribution:** [#24541 — `contributions/2026-12-10_nonlinear_latent_cov/NOTE.md`](../contributions/2026-12-10_nonlinear_latent_cov/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27167` | **Verifier SHA-256:** `aeb6b2e423617efa20c29a68f7fab06d8efeca233ac516eaa1faec0f767d4d02`
- **Verification:** **CLEAN PASS** — `python -W error verify_nonlinear_latent_cov.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonlinearLatentCov.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q/combinatorial suites covering replication subset-sum parity obstructions, 2x2 nonlinear covariance spectra, and minimax cone rates
- Formalized 20 Init-only Lean 4.36.0 theorems including empirical_var_two_point, minimax_exponent_balance, and bernoulli_variance_max_quarter (ALL_ZERO_BAD)
