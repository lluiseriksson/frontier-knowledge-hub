# The Maximum Degree of H-Free Process (`arXiv:2612.09053`)

- **Cycle:** `#3094` | **Contrib:** `#24984` | **Sweep:** `#27775`
- **Opportunity ID:** `OPP-2026-12-10-27680`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_hfree_process_degree.py`](./verify_hfree_process_degree.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9152afa618b140a068bc52028b6e74588b3c33dc3309376aeb399189b8094f5e`
- **Lean 4.36.0 Module:** [`HFreeProcessDegree.lean`](./HFreeProcessDegree.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies strictly 2-balanced 2-density monotonicity m2(K3) < m2(K4) < m2(K5) thm1.1, root-extension trajectory invariant kappa(P, R) eq:2.6, and surplus inequality nu_P(C) >= 1 + (a-1)*beta + 8*sigma eq:2.9.

- Verified 3 exact-Q random-graph-process suites confirming 1 - (v-2)/(e-1) degree exponents, K_3 subset maximization for kappa = 1/2, and surplus parameter bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including two_density_deg_exp_cleared, trajectory_kappa_bound_subset, and strictly_two_balanced_k4_lt_k5 (ALL_ZERO_BAD)
