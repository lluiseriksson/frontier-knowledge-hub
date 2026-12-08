# Sharp gradient estimates and pointwise Schauder-type estimates for degenerate or singular fully nonlinear elliptic equations with L^q data (`arXiv:2612.11097`)

- **Cycle:** `#1909` | **Contrib:** `#18420` | **Sweep:** `#19916`
- **Opportunity ID:** `OPP-2026-12-08-19946`
- **Domain:** `Fully Nonlinear Elliptic PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_fully_nonlinear_schauder_lq.py`](./verify_fully_nonlinear_schauder_lq.py) — `CHECKS=127`, `OVERALL: ALL PASS`, `CERT_SHA256=0156d787ce2448dca27fd05882832e4d96cf429423804dd086bfd44bd2fe4287`
- **Lean 4.36.0 Module:** [`lean/FullyNonlinearSchauderLq.lean`](./lean/FullyNonlinearSchauderLq.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes sharp C^{1,alpha} regularity alpha = min(alpha_0^-, (1-n/q)/(1+max(mu,0))), pointwise C^{1,beta}, and C^{2,eps} extremum regularity precisely above theta > mu + n/q.

- Verified exact Q degenerate/singular exponent laws across q > n and mu in [-1/2, 2], C^{2,eps} threshold equivalence theta > mu + n/q, and Pucci duality P^-(M) = -P^+(-M)
- Formalized 20 Init-only Lean 4.36.0 theorems for the bi-implication (1 + theta - nq) > 1 + mu <-> theta > mu + nq and Pucci operator duality (ALL_ZERO_BAD)
