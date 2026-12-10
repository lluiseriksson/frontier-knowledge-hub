# LLMGD: Compressing LLMs with Layerwise Geodesic Distances (`arXiv:2612.09079`)

- **Cycle:** `#3084` | **Contrib:** `#24974` | **Sweep:** `#27765`
- **Opportunity ID:** `OPP-2026-12-10-27670`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_llmgd_geodesic.py`](./verify_llmgd_geodesic.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ce15d1b3f1b9a2c949d395daa4884140a231a000865a0f6c74702b2cb4bf61ce`
- **Lean 4.36.0 Module:** [`LLMGDGeodesic.lean`](./LLMGDGeodesic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies constant eigenvector Theta*1 = sigma^-2 * 1 lem:inert, graph Dirichlet smoothness Tr(X^T L X) = sum w_{pq}(x_p - x_q)^2 eq:gsp, and Thompson-vs-geodesic equivalence d_T <= G <= sqrt(N)*d_T prop:equiv.

- Verified 3 exact-Q spectral graph precision suites confirming L*1 = 0, exact edge-sum Dirichlet energy 67, and squared norm sandwich bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including theta_ones_eigenvector, norm_equivalence_lower_sq, and norm_equivalence_upper_sq (ALL_ZERO_BAD)
