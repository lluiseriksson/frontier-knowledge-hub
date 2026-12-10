# Nonlinear tests of independence for circular time series (`arXiv:2612.09471`)

- **Cycle:** `#2939` | **Contrib:** `#24084` | **Sweep:** `#26730`
- **Opportunity ID:** `OPP-2026-12-10-26635`
- **Domain:** `Mathematical Statistics & Circular Data (stat.ME; stat.CO)`
- **Python Verifier (`-W error`):** [`verify_circular_independence.py`](./verify_circular_independence.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0de953b636912016350678d4b007d8eb5295bd6ac906dccdf93e8bf6c6886794`
- **Lean 4.36.0 Module:** [`CircularIndependenceTests.lean`](./CircularIndependenceTests.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact 2x2 circular quantile association CQA correlation rho(tau,tau',l,r) eq:cqa_def, Cauchy-Schwarz bounds 0 <= rho^2 <= 1, arc-complement negation symmetry, and circular modulo-1 arc length invariance Psi_1, Psi_2.

- Verified 3 exact-Q contingency/torus suites covering 2x2 CQA determinant bounds, wraparound arc lengths 2*w, and phase-coupled lag detection
- Formalized 20 Init-only Lean 4.36.0 theorems including contingency_det_identity, circular_arc_len_nonwrap, and circular_arc_len_wrap (ALL_ZERO_BAD)
