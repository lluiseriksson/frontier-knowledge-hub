# Nonstationary Entire Solutions of the Diffusive Hamilton-Jacobi Equation in a Half-Space (`arXiv:2612.09992`)

- **Cycle:** `#2736` | **Contrib:** `#22756` | **Sweep:** `#25192`
- **Opportunity ID:** `OPP-2026-12-09-25097`
- **Domain:** `Analysis of PDEs, Diffusive Hamilton-Jacobi Entire Solutions (math.AP)`
- **Python Verifier (`-W error`):** [`verify_diffusive_hj_halfspace.py`](./verify_diffusive_hj_halfspace.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=28fb3aa090b6751d49ac3d8efa01d40e035d267caeb4e5411bd29132911f869a`
- **Lean 4.36.0 Module:** [`lean/DiffusiveHJHalfspaceEntire.lean`](./lean/DiffusiveHJHalfspaceEntire.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Cole-Hopf log(1 + e^t sinh(x_N)) cancellation, subcritical scaling alpha = (2-p)/(p-1) across 6 exponents, and linear envelope bounds.

- Verified 3 exact-Q suites over Cole-Hopf log-sinh identities on Pythagorean cosh/sinh triples, 6 scaling exponents, and 4 growth-envelope nodes
- Formalized 20 Init-only Lean 4.36.0 theorems including hjTimeExpNum_eq_gradBalance, coleHopf_exact_cancellation, and subcritical_alpha_num_pos (ALL_ZERO_BAD)
