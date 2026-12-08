# Sweep #19895 — miniREM: a few-pass EM algorithm for Gaussian mixtures (`arXiv:2612.11252`, Cycle #1888)

- **Date:** 2026-12-08
- **Paper:** *miniREM: a few-pass EM algorithm for Gaussian mixtures*, `arXiv:2612.11252` (`Scalable Mixture Modeling & EM Optimization (cs.LG)`)
- **Contribution:** [#18399 — `contributions/2026-12-08_minirem_gaussian_mixtures/NOTE.md`](../contributions/2026-12-08_minirem_gaussian_mixtures/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19925` | **Verifier SHA-256:** `f72d5584e24526c733a0612ed893b236aab3e7f05e897bf63a15d1197a27c2cb`
- **Verification:** **CLEAN PASS** — `python -W error verify_minirem_gaussian_mixtures.py` -> `CHECKS=90`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MiniremGaussianMixtures.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Taylor-certified removal excess bounds on 65,536-row batches (rho=1/1024 -> <= 0.032 nats), recursive warm-up weights sum beta_s = w_t, and Pinsker KL lower gaps
- Formalized 20 Init-only Lean 4.36.0 theorems for stationary EMA weight invariance, complement telescoping, variance-vs-square-sum bounds, and F(q,theta) <= L(theta) (ALL_ZERO_BAD)
