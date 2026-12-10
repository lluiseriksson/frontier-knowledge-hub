# Propositional Dynamic Logic for Resource-Bounded Programs (`arXiv:2612.09379`)

- **Cycle:** `#2976` | **Contrib:** `#24121` | **Sweep:** `#26767`
- **Opportunity ID:** `OPP-2026-12-10-26672`
- **Domain:** `Logic in Computer Science & Dynamic Logics (cs.LO)`
- **Python Verifier (`-W error`):** [`verify_pdl_resource_bounds.py`](./verify_pdl_resource_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ecc5f53119213b0d4b076f306606e53e71c14990f92474291780a7c951022761`
- **Lean 4.36.0 Module:** [`PDLResourceBounded.lean`](./PDLResourceBounded.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies assignment commutativity pi1 = pi2, exact Hoare while-loop triangular-sum equivalence sum_{i=0}^n i = n*(n+1)/2 (pi3 = pi4), and Boolean PDL negation/intersection/converse operator laws thm:mc-GPDL.

- Verified 3 exact integer suites covering assignment commutation, 15-step while-loop vs Gauss closed form, and PDL program algebra
- Formalized 20 Init-only Lean 4.36.0 theorems including gauss_loop_invariant_all, pi3_eq_pi4_from_x0, and pdl_demorgan_not_or (ALL_ZERO_BAD)
