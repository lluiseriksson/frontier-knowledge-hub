# miniREM: a few-pass EM algorithm for Gaussian mixtures (`arXiv:2612.11252`)

- **Cycle:** `#1888` | **Contrib:** `#18399` | **Sweep:** `#19895`
- **Opportunity ID:** `OPP-2026-12-08-19925`
- **Domain:** `Scalable Mixture Modeling & EM Optimization (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_minirem_gaussian_mixtures.py`](./verify_minirem_gaussian_mixtures.py) — `CHECKS=90`, `OVERALL: ALL PASS`, `CERT_SHA256=f72d5584e24526c733a0612ed893b236aab3e7f05e897bf63a15d1197a27c2cb`
- **Lean 4.36.0 Module:** [`lean/MiniremGaussianMixtures.lean`](./lean/MiniremGaussianMixtures.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes exact component-removal cost identity c_j(I) - L_j(I) = |I|(-log(1-pi_j)-rho), O(rho^2/(1-rho)) stationary bias bound, warm-up EMA weight w_t = 1 - prod(1-alpha_s), and variational free-energy gap.

- Verified exact Q Taylor-certified removal excess bounds on 65,536-row batches (rho=1/1024 -> <= 0.032 nats), recursive warm-up weights sum beta_s = w_t, and Pinsker KL lower gaps
- Formalized 20 Init-only Lean 4.36.0 theorems for stationary EMA weight invariance, complement telescoping, variance-vs-square-sum bounds, and F(q,theta) <= L(theta) (ALL_ZERO_BAD)
