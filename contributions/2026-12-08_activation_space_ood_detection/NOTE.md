# Activation Space Learning for Out-of-Distribution Detection (`arXiv:2612.11303`)

- **Cycle:** `#1979` | **Contrib:** `#18490` | **Sweep:** `#19986`
- **Opportunity ID:** `OPP-2026-12-08-20016`
- **Domain:** `Machine Learning & Out-of-Distribution Detection (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_activation_space_ood_detection.py`](./verify_activation_space_ood_detection.py) — `CHECKS=17`, `OVERALL: ALL PASS`, `CERT_SHA256=146d9a44c12c573e95aea711c56e0d45262f4dd81af4112a205ab3c2991f3cf0`
- **Lean 4.36.0 Module:** [`lean/ActivationSpaceOodDetection.lean`](./lean/ActivationSpaceOodDetection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Normalizes intermediate layer feature maps by channel-weight norms ||w_{i,l,j}||_2 + eps and aggregates partitioned network projections h(f_i) = (1/p) sum g_theta(f_i^j).

- Verified 17 exact-Q epsilon-regularized weight normalizations, convex partition-mean envelopes, and logistic score complement symmetries
- Formalized 20 Init-only Lean 4.36.0 theorems including normDenomPos_strict, partSum2_lower_envelope, and oodMargin_scale (ALL_ZERO_BAD)
