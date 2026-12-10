# Singularly Perturbed Choquard Equation with Dirichlet Boundary Conditions (`arXiv:2612.09533`)

- **Cycle:** `#2917` | **Contrib:** `#23682` | **Sweep:** `#26263`
- **Opportunity ID:** `OPP-2026-12-10-26168`
- **Domain:** `Nonlinear PDEs & Variational Analysis (math.AP)`
- **Python Verifier (`-W error`):** [`verify_choquard_exponents.py`](./verify_choquard_exponents.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=74df3213c024851ec726b0b8c76f55cc1745f9348e1fcf66782eda13138c307b`
- **Lean 4.36.0 Module:** [`SingularChoquardDirichlet.lean`](./SingularChoquardDirichlet.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Hardy-Littlewood-Sobolev critical exponent window (2N-mu)/(N-2) > 2 iff mu < 4 (N >= 3), Brezis-Lieb splitting algebra, and Taylor quadratic remainder bounds.

- Verified 3 exact-Q suites covering HLS subcriticality/criticality exponents, Riesz potential homogeneity scaling, and variational energy splitting identities
- Formalized 20 Init-only Lean 4.36.0 theorems including hls_critical_gap_identity, hls_window_nonempty_iff_mu_lt_4, and taylor_q2_exact_remainder (ALL_ZERO_BAD)
