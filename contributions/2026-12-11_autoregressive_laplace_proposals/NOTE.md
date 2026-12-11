# Autoregressive proposals based upon Laplace approximations (`arXiv:2612.17215`)

- **Cycle:** `#3558` | **Contrib:** `#27673` | **Sweep:** `#30909`
- **Opportunity ID:** `OPP-2026-12-11-30369`
- **Domain:** `Computation (stat.CO); Methodology (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_autoregressive_laplace_proposals.py`](./verify_autoregressive_laplace_proposals.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=66da571ce2d5e5161368e08cfff3572092dd18d76aaee731d189dcf0dab2d574`
- **Lean 4.36.0 Module:** [`AutoregressiveLaplaceProposals.lean`](./AutoregressiveLaplaceProposals.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies AR-Laplace & PMH Markov chain scaling (eq:v15-derivative-Gram, eq:v8-minimal-calibration, eq:v8-cubic-operator-bound): Gram matrix det(Q_n) = (d+c)(d-c) > 0 for |rho| < 1, m_n + sigma^2/2 = 0 calibration, and (5/12)*c3^2*d_n^2/n stability for 199-param SV models.

- Verified 3 exact-Q MCMC-tuning suites confirming derivative-Gram positive definiteness, Gaussian tilt calibration, and d_n = O(n^{1/2}) cubic bound
- Formalized 20 Init-only Lean 4.36.0 theorems including gram_det_factorization, gram_diag_formula, and factor_sv_model_199_params (ALL_ZERO_BAD)
