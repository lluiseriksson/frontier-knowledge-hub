# Transport KL: Sampler-Side Regularization for Off-Policy Language Model Reinforcement Learning (`arXiv:2612.08976`)

- **Cycle:** `#3130` | **Contrib:** `#25020` | **Sweep:** `#27811`
- **Opportunity ID:** `OPP-2026-12-10-27716`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_transport_kl_sampler.py`](./verify_transport_kl_sampler.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=514b46eb00a24b978a9834c15e553a7ff82d0c78f88dae691931cce767eff02f`
- **Lean 4.36.0 Module:** [`TransportKlSampler.lean`](./TransportKlSampler.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies linear transport barycenter h_hat = h_v + xi = (h_q+h_u+h_v)/3 eq:xi/eq:thirds, positive-definite covariance Schur complement eq 17, and score-covariance identity eq:sc.

- Verified 3 exact-Q off-policy RL suites confirming barycenter affine reduction, PSD 2x2 variance-delay determinant 3*s^4 + 2*s^2*t^2 > 0, and exact conditional covariance law
- Formalized 20 Init-only Lean 4.36.0 theorems including barycenter_xi_identity, cov_det_formula, and score_cov_identity_single (ALL_ZERO_BAD)
