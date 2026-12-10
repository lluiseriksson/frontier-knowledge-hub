# Sweep #27811 — Transport KL: Sampler-Side Regularization for Off-Policy Language Model Reinforcement Learning (`arXiv:2612.08976`, Cycle #3130)

- **Date:** 2026-12-10
- **Paper:** *Transport KL: Sampler-Side Regularization for Off-Policy Language Model Reinforcement Learning*, `arXiv:2612.08976` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25020 — `contributions/2026-12-10_transport_kl_sampler/NOTE.md`](../contributions/2026-12-10_transport_kl_sampler/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27716` | **Verifier SHA-256:** `514b46eb00a24b978a9834c15e553a7ff82d0c78f88dae691931cce767eff02f`
- **Verification:** **CLEAN PASS** — `python -W error verify_transport_kl_sampler.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TransportKlSampler.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q off-policy RL suites confirming barycenter affine reduction, PSD 2x2 variance-delay determinant 3*s^4 + 2*s^2*t^2 > 0, and exact conditional covariance law
- Formalized 20 Init-only Lean 4.36.0 theorems including barycenter_xi_identity, cov_det_formula, and score_cov_identity_single (ALL_ZERO_BAD)
