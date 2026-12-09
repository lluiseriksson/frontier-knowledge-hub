# Descending Everest, Part IV: Oracle Complexity of Convex Stochastic Optimization under (L0,L1)-Smoothness (`arXiv:2612.10111`)

- **Cycle:** `#2692` | **Contrib:** `#22297` | **Sweep:** `#24703`
- **Opportunity ID:** `OPP-2026-12-09-24608`
- **Domain:** `Optimization and Control, (L0,L1)-Smoothness & Heavy-Tail Convex Optimization (math.OC)`
- **Python Verifier (`-W error`):** [`verify_l0_l1_stochastic_complexity.py`](./verify_l0_l1_stochastic_complexity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7703af0185c9bde8dd903955c90e11005a864d337a5d7bdd298a89c6b9cbdc22`
- **Lean 4.36.0 Module:** [`lean/L0L1StochasticComplexity.lean`](./lean/L0L1StochasticComplexity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rational heavy-tail conjugate inequality r + r^p/(1-r)^{p-1} <= (s/2)^p and (L0,L1) oracle gradient variance bound ell^2(v).

- Verified 3 exact-Q heavy-tail conjugate bounds (p=2,3,4) and (L0,L1) oracle second-moment envelope sigma^2 + 10*L0*Delta + 25*L1^2*Delta^2
- Formalized 20 Init-only Lean 4.36.0 theorems including heavy_tail_p2_bound, l0_l1_variance_ge_sigma_sq, and clipped_gradient_le_norm (ALL_ZERO_BAD)
