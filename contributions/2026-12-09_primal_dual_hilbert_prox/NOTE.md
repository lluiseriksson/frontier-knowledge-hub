# An adaptive primal--dual algorithm with an application to distributed convex optimisation (`arXiv:2612.10517`)

- **Cycle:** `#2550` | **Contrib:** `#21440` | **Sweep:** `#23671`
- **Opportunity ID:** `OPP-2026-12-09-23576`
- **Domain:** `Distributed Convex Optimization, Proximal Maps & Hilbert Identities (math.OC)`
- **Python Verifier (`-W error`):** [`verify_primal_dual_hilbert_prox.py`](./verify_primal_dual_hilbert_prox.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fccc08a945907301f4344ef7c72202f7ce5f86603fbac9993cf7440a4f027359`
- **Lean 4.36.0 Module:** [`lean/PrimalDualHilbertProx.lean`](./lean/PrimalDualHilbertProx.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Hilbert three-point cosine identity 2<u-v,u-w>=||u-v||^2+||u-w||^2-||v-w||^2, proximal variational inequality, and convex combination norm identity.

- Verified 3 exact-Q Hilbert three-point cosine law, quadratic proximal inequality, and strong-convexity norm identity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cosine_three_point_1d, hilbert_diff_sq_symm, and prox_gap_nonneg (ALL_ZERO_BAD)
