# A Trust-Region Algorithm for Bilevel Optimization Problems Constrained by Quasi-Variational Inequalities (`arXiv:2612.09266`)

- **Cycle:** `#3028` | **Contrib:** `#24543` | **Sweep:** `#27264`
- **Opportunity ID:** `OPP-2026-12-10-27169`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_qvi_bilevel.py`](./verify_qvi_bilevel.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=57bc5649725fafffc088343d532387e1315fe20e86e9007d9ae06d12e0acbe71`
- **Lean 4.36.0 Module:** [`QVIBilevelTrustRegion.lean`](./QVIBilevelTrustRegion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies QVI solution-set equivalence to value-function reformulation S(x) = {y in Y(x,y) : f(x,y) - V(x,y) <= 0} eq:value-function-reformulation, partial calmness exact penalty thm:exact-penalty, and trust-region acceptance ratio ared >= eta*pred.

- Verified 3 exact-Q optimization suites over box QVI value-function reformulations, exact penalty separation, and trust-region step acceptance
- Formalized 20 Init-only Lean 4.36.0 theorems including value_gap_le_zero_iff, qvi_from_value_gap, and exact_penalty_monotone (ALL_ZERO_BAD)
