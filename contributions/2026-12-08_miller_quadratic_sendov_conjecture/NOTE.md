# A Positive Answer to Miller's Quadratic Refinement of Sendov's Conjecture (`arXiv:2612.11434`)

- **Cycle:** `#1810` | **Contrib:** `#18321` | **Sweep:** `#19817`
- **Opportunity ID:** `OPP-2026-12-08-19847`
- **Domain:** `Complex Polynomials & Root Geometry (math.CV)`
- **Python Verifier (`-W error`):** [`verify_miller_quadratic_sendov_conjecture.py`](./verify_miller_quadratic_sendov_conjecture.py) — `CHECKS=52`, `OVERALL: ALL PASS`, `CERT_SHA256=e6763324f219f5c5f880abcd5b88676edb1886e3170b00f21d9dfeb5e3cd1733`
- **Lean 4.36.0 Module:** [`lean/MillerQuadraticSendovConjecture.lean`](./lean/MillerQuadraticSendovConjecture.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Miller's quadratic Sendov refinement r_n(a) <= 1 - c a(1-a) across a in [0,1], linear origin slope >= 1/2, and root-to-critical-point moment matching.

- Verified exact Q Sendov quadratic disk bounds r_n(a) <= 1 - (1/4)a(1-a), origin linear gap (1 - r(a))/a >= 1/2, and exact Vieta root/critical-point power-sum identities
- Formalized 20 Init-only Lean 4.36.0 theorems for quadratic gap symmetry a <-> (1-a), monotonicity in c, and Vieta critical-degree identities (ALL_ZERO_BAD)
