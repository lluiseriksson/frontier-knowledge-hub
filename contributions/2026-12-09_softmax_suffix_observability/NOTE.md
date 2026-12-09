# Finite-Horizon Observability and Streaming Complexity of Softmax Attention (`arXiv:2612.10650`)

- **Cycle:** `#2495` | **Contrib:** `#21000` | **Sweep:** `#23171`
- **Opportunity ID:** `OPP-2026-12-09-22697`
- **Domain:** `Softmax Attention Finite-Horizon Observability & Streaming Complexity (cs.DS, cs.CC)`
- **Python Verifier (`-W error`):** [`verify_softmax_suffix_observability.py`](./verify_softmax_suffix_observability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2abb6f424946bb5e5e0e392864b8f8a5695d8177302a62544fb731817460e691`
- **Lean 4.36.0 Module:** [`lean/SoftmaxSuffixObservability.lean`](./lean/SoftmaxSuffixObservability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact prefix-perturbation identity s*(d1-d2)*(m-g)/((d1+s)*(d2+s)), physical worst-case factor 2*M, and suffix horizon bound min(l, h).

- Verified 3 exact-Q softmax suffix observability perturbation identities, triangle inequality checks, and streaming sketch bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including softmax_prefix_perturbation_id, softmax_worst_case_two_m, and suffix_hor_monotone_h (ALL_ZERO_BAD)
